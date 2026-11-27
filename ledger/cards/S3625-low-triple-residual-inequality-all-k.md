---
id: S3625
aliases: [S3625]
kind: theorem
title: Low-triple residual inequality - low flats, M^3 triple flats, jump 4-atoms, Ov_5, at every k
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S3624, S3626]
assumes: []
concludes: []
related: [S3271, S3272, S3267, S3275, S3277, S3101, S3569, S2947]
proofs: [attacks/round35-repair/succ-01-note.md#sec-5]
referees: [attacks/round36-referee/referee-N87.md]
superseded_by:
tags: [round35, k7, slicing, jump-cells, low-triple, hilbert-function]
lean:
statement_sha: 308a2e0b801d2032
---

## Statement

In the setting of S3624 with $\mu_0=4$, let $T_3=T_*(e_{\mathrm{sh}}+2)+\Delta_3$, $T_4=T_*(e_{\mathrm{sh}}+4)+\Delta_4$, and let $d\ge\max(T_3+2,T_4+3)$ be an integer. Let $\mathcal J\subseteq\mathbb F_2^n$ be the union of the atoms $\Omega_{Q,a}^\circ$ over active $4$-atoms $(Q,a)\notin\mathcal H_4$ with $\dim A_S>d$ for all four $S\in\binom Q3$. Then, with $M_{\mathrm{deep}}=|H_{\mathrm{deep}}|$,
$$\binom nk\le|L|\,D_k\big(T_*(e_{\mathrm{sh}}+2)\big)+\binom{M_{\mathrm{deep}}}3D_k(d)+h_{\mathcal J}(k)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U}(k),$$
and $h_{\mathcal J}(k)\le J\,D_k(T_4+3)$ where $J$ is the number of $4$-cells contributing to $\mathcal J$.

## Description

The sound form of S3271 and of S3272(2), at every $k$. A residual point of a 3-atom lies in $A_S$ with $\dim A_S\le T_3+2\le d$. A residual point of a 4-atom lies in all four $A_S$, $S\subset Q$; if one of them has dimension $\le d$ the point is absorbed there (the inclusion $A_Q\subseteq A_S$, as in S2947(2)), otherwise it is in $\mathcal J$. There is no case split on types, valuations or $H_4$-ness, so the residual sets exhaust by construction (the review's objection to S3271). The condition $d\ge\max(T_3+2,T_4+3)$ repairs the absorption of S3272, which failed for $\Delta_3>\Delta_4+3$.

Reading at $k=7$. $H_{\mathrm{deep}}=H_{\ge3}$ means $e_{\mathrm{sh}}=2$ in the convention of S2240, so at $\Delta=0$, $T_3=T_*(4)$, $T_4=T_*(6)$: for $\binom n7>64$, $T_3=31$, $T_4=38$, $d=41$ is allowed. In the old parameter these are $a_N+24$, $a_N+31$. Route 01's "$e_{\mathrm{sh}}=0$, $H_{\mathrm{deep}}=H_{\ge3}$, $a_N+17$" mixes conventions, the mismatch R15 reports for S3101: at depth $2$ the exception locus lies in $\mathrm{Ov}_3(H_{\ge1})$.

Forcing. For $M=o(n^{7/3})$ the first two terms are $o(\binom n7)$ at fixed $d$, so $h_{\mathcal J}(7)+h_{\mathrm{Ov}_5(H_{\ge3})\setminus U}(7)\ge(1-o(1))\binom n7$. No logarithm is lost, since $a_\#=7$. This is unconditional and says where a cheap decomposition must live. It is not a lower bound on $M$, and no bound of the shape $J\,D_7(T_4+3)$ can finish the job: S3569 realizes $\Omega(n^7)$ jump cells on $O(n^2\log n)$ support flats.

## Evidence

`attacks/round35-repair/succ-01-note.md` Section 5, Theorem 5.1.

## History

- 2026-10-30 created in round 35 by agent succ-01, successor of S3271 and S3272(2).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N87.md`): Correct. Every point of $\mathrm{Res}_3\cup\mathrm{Res}_4$ lies in a low triple flat or $\mathcal J$; S3624 and S3626 give the rest. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
