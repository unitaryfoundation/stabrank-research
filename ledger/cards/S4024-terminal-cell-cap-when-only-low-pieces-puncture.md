---
id: S4024
aliases: [S4024]
kind: theorem
title: Terminal cell cap on a flat punctured only by low pieces
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S4010]
assumes: []
concludes: []
related: [S3205, S3204, S4021, S4018]
proofs: [attacks/round35-repair/W2-L-note.md#s4024]
referees: [attacks/round36-referee/referee-N71.md]
superseded_by:
tags: [round35, terminal-cell, layer-cell-hull, fixed-k]
lean:
statement_sha: 53eb0ce74f5634af
---

## Statement

In the setting of [[S4010]], let $T\subseteq H$, let $F\subseteq A_T$ be an affine flat with $F\cap A_l\subseteq U_{\le T_*}$ for every $l\in H\setminus T$, let $b$ be a cell exponent of $T$ on $F$, and suppose $|F\cap\Lambda_k|\le2^{T_*}$. Then
$$\dim F\le T_*+b+\log_2(|L|+1).$$

## Description

What route 46 Theorem 6.1(2)(a) proves. With $b$ from S4021 and $F$ a singleton-pinned flat or $F_*(T)$ of a deep 4-cell, it gives the route's two displays $T_*+6+\lceil\log_2(|L|+1)\rceil$, with $5$ or $0$ for $6$ in the special cases. The layer condition is automatic at the route's threshold $T_*=a_N-1+\lceil5k/2\rceil$: $|F\cap\Lambda_k|\le\binom nk\le2^{T_*}$. The route's reason for the second display, Theorem 5.1(2), has a $d^+$ term and does not give it; the count here does. The hypothesis "no high puncture" is the route's "$F_*(T)\cap\mathrm{Ov}_5(H_{\mathrm{deep}})=\emptyset$", with all of $H$.

Relation to S3205. The sealed card is a different theorem from route Theorem 6.1: it tabulates $d_{\mathrm{tr}}$, which is defined nowhere, and its clause 2 is false (R20: a 2-cell on $\mathrm{Odd}(\mathbb F_2^6)\times\{0\}$ at $k=3$, $d_*=5=d_{\mathrm{tr}}$, unpunctured; and two pieces on $\mathrm{Odd}(\mathbb F_2^{10})$ with $120$ point punctures, where a $d_0$-flat hits punctures of codimension above $d_0$). Item 3 is vacuous. Theorem 6.1 itself splits as follows. (1) is route 26 Theorem 3.1(2), see `attacks/round35-repair/W2-L-report.md`. (2)(a): this card. (2)(b): S4025. (2)(c): S4013 with the condition $d_*(T)\ge k_0+d^+$ restored. (3): a table from a script with no log, not carded.

## Evidence

- `attacks/round35-repair/W2-L-note.md`, section S4024.
- `attacks/round35-repair/referee-R20.md`, S3205.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3205.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N71.md`): Correct. $F\cap\mathcal P_T\subseteq U_{\le T_*}$, so $2^{\dim F-b}\le|L|2^{T_*}+2^{T_*}$. All hypotheses are stated; nothing further is claimed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
