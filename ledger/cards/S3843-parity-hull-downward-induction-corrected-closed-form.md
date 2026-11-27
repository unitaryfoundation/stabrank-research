---
id: S3843
aliases: [S3843]
kind: theorem
title: Parity-hull 2(m-1)-step downward induction with corrected closed form
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S3842]
assumes: []
concludes: []
related: [S2946, S2622]
proofs: [attacks/round35-repair/W2-D-note.md#sec-2, attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md#thm-43]
referees: [attacks/round37-referee/referee-R01.md]
superseded_by:
tags: [downward-induction, parity-hull, successor]
lean:
statement_sha: 7062b7189c19f1d5
---

## Statement

In the setting of `S3842`, let $\mu_0\ge2$ and define $d^{\mathrm{par}}_{\mathrm{cut}}(\mu_0+1):=T_*$ and $d^{\mathrm{par}}_{\mathrm{cut}}(m):=d^{\mathrm{par}}_{\mathrm{cut}}(m+1)+2(m-1)+\lceil\log_2M\rceil+2$ for $2\le m\le\mu_0$, so that
$$d^{\mathrm{par}}_{\mathrm{cut}}(m)=T_*+(\mu_0-m+1)(\mu_0+m-2)+(\mu_0-m+1)\big(\lceil\log_2M\rceil+2\big).$$
Assume $2^{T_*-2}>D_k\big(d^{\mathrm{par}}_{\mathrm{cut}}(2)+1\big)$. If $F$ is the hull of `S3842` for some $T$ with $2\le|T|=m\le\mu_0$, and $\dim(F\cap A_l)\le d^{\mathrm{par}}_{\mathrm{cut}}(m+1)$ for all $l\in H\setminus T$, then $\dim F\le d^{\mathrm{par}}_{\mathrm{cut}}(m)$.

## Description

Clause 2 of S2946 with the closed form corrected. The root wrote $(\mu_0-m)(\mu_0+m-1)$ for $\sum_{j=m}^{\mu_0}2(j-1)$; the true value is $(\mu_0-m+1)(\mu_0+m-2)$, and the two differ by $2(m-1)$ for every $m\ge2$. At $\mu_0=m=2$ the recursion gives $T_*+\lceil\log_2M\rceil+4$ against the sealed $T_*+\lceil\log_2M\rceil+2$ (R08). The recursion was right, so the induction stands. The saving against S2622(2) is $\frac12(\mu_0-m+1)(\mu_0+m-2)$, and S2622(2) has the same slip in its closed form.

## Evidence

Hypotheses of `S3842` checked for all $d>d^{\mathrm{par}}_{\mathrm{cut}}(m)$ in `attacks/round35-repair/W2-D-note.md#sec-2`.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 2 of S2946.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R01.md`): Correct. Closed form equals the recursion; both size hypotheses of S3842 hold for $d>d^{\mathrm{par}}_{\mathrm{cut}}(m)$; the partner has dimension $\ge d^{\mathrm{par}}_{\mathrm{cut}}(m+1)+2$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
