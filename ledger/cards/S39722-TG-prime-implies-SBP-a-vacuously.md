---
id: S39722
aliases: [S39722]
kind: theorem
title: reduction - TG-prime with constants (delta, eps'', m0'') implies SBP_a (S39444) with (a, delta, eps) for every a >= 0 and 0 < eps < eps'', vacuously, with m0 = max(m0'', ceil((1+delta)^(1/(eps''-eps))))
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004]
assumes: [S38190]
concludes: [S39660]
related: [S39446, S39721, S38191]
proofs: [attacks/round60-skeleton-uncertainty/10-referee-05.md]
referees: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
superseded_by:
tags: [reduction, W-tower, restatement, round60]
lean:
statement_sha: 4914d86356abaf15
---

## Statement

Suppose TG$'$ ([[S38190]]) holds with constants $\delta>0$, $\epsilon''>0$, $m_0''$: for $m\ge m_0''$ and $1\le j\le3\log_2m/\log_2(1+\delta)$, $\chi(W_m^{\otimes(j+1)})\ge\min((1+\delta)g_j,m^{2+\epsilon''})$ with $g_j=\chi(W_m^{\otimes j})$. Then for every $a\ge0$ and every $\epsilon\in(0,\min(\epsilon'',1)]$ with $\epsilon<\epsilon''$, SBP$_a$ ([[S39444]]) holds with constants $a,\delta,\epsilon$ and $m_0=\max(m_0'',\lceil(1+\delta)^{1/(\epsilon''-\epsilon)}\rceil)$.

## Description

Proof: SBP$_a$ is a statement about every $(m,j)$ in range with $g_j<m^{2+\epsilon}$ and $\chi(W_m^{\otimes(j+1)})<(1+\delta)g_j$. At such $(m,j)$, TG$'$ forces $\chi(W_m^{\otimes(j+1)})\ge m^{2+\epsilon''}$, since the other branch of the minimum fails. Then
$$m^{2+\epsilon''}\le\chi(W_m^{\otimes(j+1)})<(1+\delta)m^{2+\epsilon},$$
i.e. $m<(1+\delta)^{1/(\epsilon''-\epsilon)}$. So for $m\ge m_0$ there is no such $(m,j)$, and SBP$_a$ holds vacuously. $\square$

Line 02 notes "TG$'\Rightarrow$SBP$_a$ vacuously" as a restatement check. This card records the shift $\epsilon''\to\epsilon$, which is needed because SBP$_a$ caps $g_j$ while TG$'$ caps the minimum.

With [[S39446]] (SBP$_a\wedge$AND$_A\Rightarrow$TG$'$ for $A>2+a+\epsilon$) and [[S39721]], the split SBP$_a\wedge$AND$_A$ is TG$'$ modulo AND, up to the change of $\epsilon$.

## Evidence

`attacks/round60-skeleton-uncertainty/10-referee-05.md`, §2.1.

## History

- 2026-11-23 created in round 60 by referee 10 (refereeing line 05).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
