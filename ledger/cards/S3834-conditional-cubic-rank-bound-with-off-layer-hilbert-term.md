---
id: S3834
aliases: [S3834]
kind: theorem
title: Conditional cubic Dicke rank bound at k = 3 with an off-layer Hilbert term in the hypothesis
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S2700, S2705]
assumes: []
concludes: []
related: [S2708, S2345, S2346, S3831]
proofs: [attacks/round35-repair/W2-C-note.md#s3834]
referees: [attacks/round37-referee/referee-R06.md]
superseded_by:
tags: [Dicke, third-layer, conditional-reduction, three-way-intersection, successor]
lean:
statement_sha: f45c229bc7ae2c04
---

## Statement

Let $k=3$, $e_{\mathrm{sh}}=0$, $a_2=\lceil\log_2\binom n3\rceil$, $T_*=a_2-1+8$, and let $h$ be the Hilbert function of [[S0047]]. For a stabilizer decomposition of $\mathbf 1_{\Lambda_3}$ of rank $M=\chi(D^n_3)$, in the notation of [[S2705]], let $T_3\ge T_*$, let $\mathcal T_{\mathrm{cov}}\subseteq\binom{H_{\mathrm{deep}}}3$, and put
$$E:=\big(\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}\big)\setminus\bigcup_{T\in\mathcal T_{\mathrm{lo}}(T_3)}A_T,\qquad E_{\mathrm{off}}:=E\setminus\Lambda_3.$$
Suppose $E\cap\Lambda_3\subseteq\bigcup_{T\in\mathcal T_{\mathrm{cov}}}A_T$, and that for some $\delta\in(0,1]$
$$\big|\mathcal F_{\mathrm{lo}}^{\max}(T_3)\big|D_3(T_3)+h_{E_{\mathrm{off}}}(3)+\sum_{\substack{T\in\mathcal T_{\mathrm{cov}}\\0\in A_T}}\Big[\binom{s_0(A_T)}3+s_0(A_T)P(A_T)+N_3^{\mathrm{odd}}(A_T)\Big]+\sum_{\substack{T\in\mathcal T_{\mathrm{cov}}\\A_T\ne\emptyset,\ 0\notin A_T}}\Big[\binom{s_0(A_T)}2s_b(A_T)+s_0(A_T)P_b(A_T)+|\mathcal F_{3,3}(A_T)|\Big]\le(1-\delta)\binom n3.$$
Then
$$\chi(D^n_3)\ \ge\ |L|\ \ge\ \frac{\delta\binom n3}{D_3(a_2+7)}=\Omega_\delta\!\left(\frac{n^3}{\log^3n}\right).$$

## Description

Corrected form of the deprecated [[S2708]]. The root's cover and charge were on $\Lambda_3$ only, but [[S2705]](1) needs $E_{\mathrm{hi}}$ to cover the off-layer points of $\mathrm{Ov}_3$ too, and [[S2422]] does not remove them (`attacks/round35-repair/referee-R05.md`). The new term $h_{E_{\mathrm{off}}}(3)$ pays for those points; the rest of the hypothesis is unchanged, and the root's parenthetical on [[S2422]] is dropped. If $E\subseteq\Lambda_3$ the term vanishes and the root's sum remains.

The brackets are $|A_T\cap\Lambda_3|$ by [[S2700]], with $P_b$, $\mathcal F_{3,3}$ as there. Whether $h_{E_{\mathrm{off}}}(3)$ can be made small is open. Same shape as [[S3831]].

## Evidence

Proof: `attacks/round35-repair/W2-C-note.md`, section S3834.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2708.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R06.md`): Correct. S2705(1) with $E_{\mathrm{hi}}=E$, re-derived from S4060 at $e=2$ and $T=a_N+7$; brackets equal $\lvert A_T\cap\Lambda_3\rvert$ by S2700; subadditivity pays $E_{\mathrm{off}}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
