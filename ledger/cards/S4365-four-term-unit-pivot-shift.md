---
id: S4365
aliases: [S4365]
kind: lemma
title: Four-term unit-pivot shift identity on a set with locked relative phases
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S3870]
assumes: []
concludes: []
related: [S3564, S3085, S3086, S3750, S3928, S4366]
proofs: [attacks/round38-prove/P05-note.md#s4365]
referees: [attacks/round38-prove/referee-Q10.md]
superseded_by:
tags: [Dicke, unit-pivot-shift, 4-cells, 2plus1plus1, successor, round38]
lean:
statement_sha: 832bbef131d044d7
---

## Statement

Let $Q=\{l_1,l_2,l_3,l_4\}$ be pieces with $A_Q\ne\emptyset$, let $\Omega\subseteq A_Q$, and let $\zeta,\eta,\xi\in\mu_4$ with $\tau_{l_2}=\zeta\tau_{l_1}$, $\tau_{l_3}=\eta\tau_{l_1}$, $\tau_{l_4}=\xi\tau_{l_3}$ on $\Omega$. Put $u_1=\bar\xi\bar\eta$, $u_2=\bar\xi\bar\eta\zeta$, $u_3=\bar\xi$, $u_4=1$. For $d\in\mathbb Q(i)^4$ write $d_j$ for the entry at $l_j$.

1. On $\Omega$, $\tau_{l_j}=u_j\tau_{l_4}$, so $\sum_jd_j\tau_{l_j}=\big(\sum_ju_jd_j\big)\tau_{l_4}$, and $\sum_ju_jd_j=d_4+\bar\xi\big(d_3+\bar\eta(d_1+\zeta d_2)\big)$.
2. Let $c,d,c'\in\mathbb Q(i)^4$ with $c'=c+d$ and let $p\in\{1,2,3,4\}$. If $d_p=-\bar u_p\sum_{j\ne p}u_jd_j$, then $\sum_jd_j\tau_{l_j}\equiv0$ on $\Omega$ and
$$c'_p=\bar u_p\Big(\sum_ju_jc_j-\sum_{j\ne p}u_jc'_j\Big).$$
So if $\sum_ju_jc_j\in\varpi^{-e}R$ and $\sum_{j\ne p}u_jc'_j\in\varpi^{-e}R$, then $c'_p\in\varpi^{-e}R$.
3. In the setting of [[S2240]] with $e_{\mathrm{sh}}=e$, if $Q\subseteq H_{\mathrm{deep}}$, $c_j=c_{l_j}$ and $\emptyset\ne\Omega\subseteq C_Q^{\mathrm{deep}}\setminus U_{\le T_*}$, then $\sum_ju_jc_j\in\varpi^{-e}R$.
4. If moreover $\zeta_u\in\mu_4$ and $c_u-\zeta_uc_p\in\varpi^{-e}R$, then $c_u+\zeta_ud_p=(c_u-\zeta_uc_p)+\zeta_uc'_p$, which lies in $\varpi^{-e}R$ whenever $c'_p$ does.

## Description

Clause 1 of S3564, with hypotheses made explicit. At $p=4$, $\xi=\zeta_{34}$, the sum $\sum_ju_jc_j$ is the residual $\tilde c^{(b)}_{l_4}(Q)$ and clause 2 is the sealed 4-term rule. No depth hypothesis is needed: the unit coefficients do all the work. The residual lies in $\varpi^{-e}R$ by clause 3, given a non-empty pure branch. Clause 4 is the propagation to a 2-cell component, where $\zeta_u$ is the unit of S3085 with $c_u-\zeta_uc_p\in\varpi^{-e}R$.

## Evidence

`attacks/round38-prove/P05-note.md`, section S4365.

## History

- 2026-10-31 created in round 38 by agent P05 as successor of S3564, clause 1.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q10.md`): Correct. All four clauses are unit algebra over $\mu_4$, rechecked term by term; clause 3 is S2240(1) on a pure cell. Only a `uses` addition for the symbol $C_Q^{\mathrm{deep}}$. |
- 2026-10-31 Created as successor of S3564, clause 1; see attacks/round38-prove/P05-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
