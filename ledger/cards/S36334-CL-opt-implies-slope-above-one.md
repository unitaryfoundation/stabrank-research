---
id: S36334
aliases: [S36334]
kind: theorem
title: CL_opt with ratio R implies gamma(a,b) >= R (a+b - 4E'), so liminf gamma(m,m)/m >= 2R and liminf chi(D^n_2)/n >= R
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S36330, S0320]
assumes: []
concludes: []
related: [S36171, S36173, S36095, S1125, S0338, S36333]
proofs: [attacks/round54-second-layer/17-rate-above-one.md]
referees: [attacks/round54-second-layer/19-referee-17.md]
superseded_by:
tags: [W-state, product, reduction, Lagrangian, second-layer]
lean:
statement_sha: eeb8e279924b9dc1
---

## Statement

If [[S36333]] holds with constants $R,\epsilon,E_0$, then for all $m$ and all $1\le a,b\le m$ with $\min(a,b)\ge E'(m):=\max\big(E_0,(2Rm)^{1/2+\epsilon}\big)$,
$$\chi(W_a\otimes W_b)\ \ge\ R\,\big(a+b-4E'(m)\big).$$
Consequently $\liminf_m\chi(W_m\otimes W_m)/m\ge2R$ and $\liminf_n\chi(D^n_2)/n\ge R$; if [[S36333]] holds for every $R>1$ (with $\epsilon,E_0$ depending on $R$), then $\chi(D^n_2)/n\to\infty$.

## Description

Strong induction on $a+b$ with potential $\Phi=R(a+b-4E')$, a fresh optimal decomposition at each step. If $K=\gamma(a,b)<\Phi$ then $K<2Rm$, so $b\ge K^{1/2+\epsilon}$ and [[S36333]] gives $t$ and $r$; the cluster move [[S36330]] on $P\subseteq B_1$ ($|P|=r+1\le a/2$, inside an information set of $\pi_{B_1}(A_t)$) gives $K\ge R(r+1)+\gamma(a-r-1,b)$. Either the new shape is in range (induction), or $a-r-1<E'$, which forces $a,b<2E'$ and $\Phi<0$. For $D^n_2$ use $\frac12(I-Z_{B_1})\delta_{n,2}=W_{\lfloor n/2\rfloor}\otimes W_{\lceil n/2\rceil}$ ([[S0320]]). The move rate $R>1$ escapes the cap [[S36173]](a), which covers rate-$\le1$ moves only. The polynomial form needed for [[S1125]] would need $R$ growing with $m$ and $E'$ controlled in $R$; not claimed.

## Evidence

`attacks/round54-second-layer/17-rate-above-one.md`, Section 1.7 (Theorem E).

## History

- 2026-11-22 created in round 54 by line 17.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); one-sided assumes/concludes moved to related: S36333; refereed by attacks/round54-second-layer/19-referee-17.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
