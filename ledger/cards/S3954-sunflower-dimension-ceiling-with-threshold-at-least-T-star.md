---
id: S3954
aliases: [S3954]
kind: theorem
title: Sunflower dimension ceiling, one downward step, with supersets bounded by some d at least T_*
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2303, S2620, S2621, S3953]
assumes: []
concludes: []
related: [S3122, S3125, S2825, S3366]
proofs: [attacks/round35-repair/W2-I-note.md#sec-2]
referees: [attacks/round37-referee/referee-R29.md]
superseded_by:
tags: [round35, Dicke, sunflower-subflat, downward-induction]
lean:
statement_sha: d839a061c021ad1d
---

## Statement

In the setting of `S3953`, let $d \ge T_*$ be an integer such that every $T' \supsetneq T$ in $H$ with $A_{T'} \cap F_p \not\subseteq \Lambda_k \cup U_{\le T_*}$ satisfies $\dim(A_{T'} \cap F_p) \le d$. Then
$$p - 1 \le d + \psi_*(|T|) + \lceil \log_2 M \rceil + 2.$$

## Description

Replaces S3122(3), which is deprecated. The route defines $d_{\mathrm{sf}}(\mu_0 + 1) := T_*$ and its summary has $\max(T_*, d_{\mathrm{sf}})$; the card dropped this, and the sealed clause is false with a vacuous hypothesis at $d_{\mathrm{sf}} = 0$ (Ex B at $k = 2$ with subcubes of dimension at most $n/2$, `attacks/round35-repair/referee-R16.md`). The route's proof also skips the case $p - 1 < r_T + 2$, where the monomial argument has no room. The note treats it: then $p \le 3M$, and the count on $F_p$ itself closes.

This is a single step, not an induction. The hypothesis is on $\dim(A_{T'} \cap F_p)$, and a bound on the largest sunflower inside the cell of $T'$ says nothing about it, because $A_{T'} \cap F_p$ has no layer points. So the step does not iterate, which is why S3125(2) fails. See S3957 and the report.

## Evidence

`attacks/round35-repair/W2-I-note.md`, section 2.

## History

- 2026-10-30 created in round 35 by agent W2-I as the successor of S3122(3).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R29.md`): Correct. Note (2.1) holds: $d\ge T_*$ covers $L$, $T\cup\{l'\}$ qualifies by S2621(1). Case $p-1\ge r+2$ uses S3953(2); otherwise $p\le3M$ and $7M2^d\le3M$ is false. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
