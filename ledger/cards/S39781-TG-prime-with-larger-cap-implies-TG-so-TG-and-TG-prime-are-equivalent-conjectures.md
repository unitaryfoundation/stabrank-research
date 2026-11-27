---
id: S39781
aliases: [S39781]
kind: theorem
title: TG-prime with cap exponent eps'' implies TG with any eps < eps'' (same delta, m0 raised to (1+delta)^(1/(eps''-eps))); so TG (S38019) and TG-prime (S38190) are equivalent as existential conjectures
status: proved
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004]
assumes: [S38190]
concludes: [S38019]
related: [S38191, S38192, S39444, S39660, S39662, S39722]
proofs: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
referees: []
superseded_by:
tags: [reduction, W-tower, restatement, round60]
lean:
statement_sha: 7723a37fb7a4ef19
---

## Statement

Suppose S38190 holds with constants $\delta>0$, $\epsilon''\in(0,1]$, $m_0''$. Then for every $\epsilon\in(0,\epsilon'')$, S38019 holds with constants $\delta$, $\epsilon$ and $m_0=\max\big(m_0'',\lceil(1+\delta)^{1/(\epsilon''-\epsilon)}\rceil\big)$. Consequently the statement "S38019 holds for some constants" is equivalent to "S38190 holds for some constants".

## Description

**Proof.** Let $m\ge m_0$, $1\le j\le3\log_2m/\log_2(1+\delta)$, $g_j=\chi(W_m^{\otimes j})<m^{2+\epsilon}$. Then
$$(1+\delta)g_j<(1+\delta)m^{2+\epsilon}\le m^{\epsilon''-\epsilon}m^{2+\epsilon}=m^{2+\epsilon''},$$
so the minimum in S38190 is $(1+\delta)g_j$, and S38190 gives $\chi(W_m^{\otimes(j+1)})\ge(1+\delta)g_j$, which is S38019. The converse direction, TG ⇒ TG$'$ with the same constants, is in [[S38191]]'s Description: if $g_j\ge m^{2+\epsilon}$, use $\chi(W_m^{\otimes(j+1)})\ge g_j$. $\square$

**Meaning.**
- S38190's title ("weaker than TG") is right at fixed constants only. The difference between the two conjectures is the cap-crossing step, and an $\epsilon$-shift removes it.
- The same shift makes line 02's uncapped SBP$_a$ (S39444) implied by TG$'$ ([[S39722]]). Combined with [[S39662]](b), S39444 ∧ AND$_A$ ⇒ TG ⇒ TG$'$.
- So "S39444 is TG-strength, not TG$'$-strength" (referee 08) is a statement about constants. The capped card [[S39660]] remains the cleaner target: no shift is needed there.
- Nothing about the goal changes. [[S38191]] uses either form.

## Evidence

`attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md`, §2.4 (referee 12).

## History

- 2026-11-23 created in round 60 by referee 12 (second check of the wave-1 referee cards).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
