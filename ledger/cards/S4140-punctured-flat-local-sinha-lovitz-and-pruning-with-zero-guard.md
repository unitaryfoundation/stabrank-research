---
id: S4140
aliases: [S4140]
kind: theorem
title: Punctured-flat local Sinha-Lovitz bound under a sign guard and sharpened downward cell pruning with the deep clause capped at level 130
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S2240, S2242, S2303, S2781, S2782, S4090, S4262]
assumes: []
concludes: []
related: [S2783, S2421, S2422, S2545, S2780, S2149]
proofs: [attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md, attacks/round36-referee/referee-N10.md, attacks/round36-referee/Z7-note.md#s4140]
referees: [attacks/round37-referee/referee-R33.md]
superseded_by:
tags: [round36, sinha-lovitz, downward-induction, cell-pruning, successor]
lean:
statement_sha: 94113dd58a23abcc
---

## Statement

In the setting of [[S2782]], with $c_l\in K=\mathbb Q(i)$, put $b^*(1):=0$, $b^*(2):=2$, $b^*(m):=\min\big(3(m-1),\,12\sqrt{m\log_2(2m)}\big)$ for $m\ge3$, and $d^+_{\mathrm{SL-RM}}(m,k):=\min\{d_0\in\mathbb N:2^{d_0-b^*(m)-1}>D_k(d_0)\}$. Call $T$ flat-closed in a family $H'$ if $T=\{l\in H':A_l\supseteq A_T\}$.

1. Let $T\subseteq H$, $x_0\in(C_T^H\setminus U_{\le T_*})\cap\Lambda_k$, and let $F=\bigcap_{l\in S_{\mathrm{low}}}H_l(x_0)\subseteq A_T$ be a slice as in [[S2782]] with $d'=\dim F=\dim A_T-r_{\mathrm{low}}\ge2k$. Put $\rho:=\rho_T(F)$ ([[S2781]]) and $Z:=\dim A_T-r_{\mathrm{low}}-k\log_2(\dim A_T)-2$. If
$$\frac{\big|F\cap\big(\bigcup_{l\in S_{\mathrm{high}}}B_l\cup U_{\le T_*}\big)\big|}{2^{d'}}\le2^{-12\sqrt{\rho\log_2(2\rho)}-1},$$
then $12\sqrt{\rho\log_2(2\rho)}\ge d'-k\log_2d'-2$. If moreover $Z\ge0$, then $|T|\ge\rho\ge Z^2/\big(288\log_2(\dim A_T)\big)$.

2. Fix an integer $\mu_0\ge1$ and define $d_{\mathrm{cut}}^{\mathrm{SL-RM}}(\mu_0+1):=T_*$ and $d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m):=d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m+1)+\lceil b^*(m)\rceil+\lceil\log_2M\rceil+1$ for $1\le m\le\mu_0$, so that
$$d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m)=T_*+\sum_{j=m}^{\mu_0}\lceil b^*(j)\rceil+(\mu_0-m+1)\big(\lceil\log_2M\rceil+1\big),$$
with $\sum_{j=1}^{\mu_0}\lceil b^*(j)\rceil=0,2,8,17,29$ for $\mu_0=1,2,3,4,5$ and $O(\mu_0^{3/2}\sqrt{\log\mu_0})$ for large $\mu_0$. Then:
   - **(a)** For $e_{\mathrm{sh}}\ge0$ and $H_{\mathrm{deep}}$ as in [[S2240]]: every $T$ flat-closed in $H_{\mathrm{deep}}$ with $1\le|T|\le\min(\mu_0,130)$, whose proper supersets $T'\supsetneq T$ flat-closed in $H_{\mathrm{deep}}$ satisfy $\dim A_{T'}\le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|+1)$, has $\sum_{l\in T}c_l\tau_l(x)\in\varpi^{-e_{\mathrm{sh}}}R$ for all $x\in A_T$ whenever $\dim A_T>d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|)$.
   - **(b)** Every $T$ flat-closed in $H$ with $1\le|T|\le\mu_0$, whose proper supersets $T'\supsetneq T$ flat-closed in $H$ and meeting $A_T\setminus U_{\le T_*}$ satisfy $\dim A_{T'}\le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|+1)$, has $g_T^H\equiv0$ on $A_T$ and $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k=\emptyset$ whenever $\dim A_T\ge\max\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|)+1,\ d^+_{\mathrm{SL-RM}}(|T|,k)\big)$.

## Description

Successor of S2783, which is Wrong. Clause 1 of the root fails when $Z<0$: a $k=1$ decomposition has $\rho=2$ and $Z^2=(\log_2n)^2$, so the sealed lower bound grows with $n$. Here the guard $Z\ge0$ is added and the bound holds without the root's $O(1)$; the inequality before it holds always. The root's $\Omega(\cdot)$ tail is dropped.

Clause 2(a) of the root was unproved from level $131$ on: $P_T^{\mathrm{bad}}$ has only the degree bound $3(m-1)$, Sinha-Lovitz bounds $\mathrm{supp}\,g$ and not the non-integrality set, and $12\sqrt{m\log_2(2m)}<3(m-1)$ from $m=131$. So (a) is capped at level $130$, per level, for every $\mu_0$. Clause 2(b) stands for all $\mu_0$.

The hypothesis $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}=\emptyset$ and its parenthesis are gone: no proof step uses them, and the second one needed absorbed flats counted in $M$. The word "at $e_{\mathrm{sh}}=0$" in (b) is gone too, since (b) uses no valuation.

Dependencies: S2780 was never invoked. S2421, S2422 and S2545 are replaced by a direct count; S2303(2) gives the Sinha-Lovitz support bound and S2781(2),(3) the degree and two-cell bounds. S2240(1) is what makes $P_T^{\mathrm{bad}}$ vanish on the cell in (a).

## Evidence

- `attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md`, Section 4, Theorem 4.1.
- `attacks/round36-referee/referee-N10.md`, sections 2 and 4, S2783: counterexample, the $Z\ge0$ repair, and the $m=2$ case.
- `attacks/round36-referee/Z7-note.md`, section S4140: the direct proof of clause 2.

## History

- 2026-10-30 created in round 36 by agent Z7, successor of S2783.
- 2026-10-30 attacks/round36-referee/Z7-report.md: successor of S2783.
- 2026-10-31 Clause 2(a) at $m=2$ uses the $\frac34$ atom bound, now S4262(1); see attacks/round36-referee/Y10-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R33.md`): Minor. Clause 1 with $Z\ge0$ and clause 2 re-derived, including 130/131. Slip: at $m=2$ the note cites S2242(2) when the cell may be empty; a direct $\varpi^3$ count repairs it. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
