---
id: S3856
aliases: [S3856]
kind: theorem
title: Phantom-vacuum cancellation and reduced exponent on deeper subflats of the zero-support kernel
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S3854, S3855]
assumes: []
concludes: []
related: [S2961, S2622]
proofs: [attacks/round35-repair/W2-D-note.md#sec-6]
referees: [attacks/round37-referee/referee-R01.md]
superseded_by:
tags: [singleton-pinning, phantom-cluster, kraft-inequality, successor]
lean:
statement_sha: 7750bf2b64c1e51e
---

## Statement

In the setting of `S3855`, suppose $g_{T'}^H\equiv0$ on $E_{T'}\ne\emptyset$. Then $g_{T'\setminus T}^H=-g_T^H$ on $E_{T'}$. If $T''\supsetneq T'$ in $H$ has $E_{T''}:=E_0\cap A_{T''}\ne\emptyset$, then $g_{T''}^H=g_{T''\setminus T'}^H$ on $E_{T''}$, and if this function is not identically zero on $E_{T''}$, then
$$\sum_{\substack{l'''\in H\setminus T''\\E_{T''}\cap A_{l'''}\ne\emptyset}}2^{-\mathrm{codim}_{E_{T''}}(E_{T''}\cap A_{l'''})}\ge2^{-b^*(T''\setminus T',E_{T''})}-|L|\,2^{\min(d_{T''},T_*)-d_{T''}}.$$
If $|T''\setminus T'|=1$, then $(E_{T''}\cap C_{T''}^H)\setminus U_{\le T_*}=\emptyset$.

## Description

Clause 3 of S2961, with the Kraft lines of 3(b) corrected in the same way as `S3855`: the sum runs over all of $H\setminus T''$. R10's example for the sealed form: on $\{00,11\}$ take coefficients $-1,\frac12,-\frac12$, $T'=\{1,2\}$, $T''=\{1,2,3\}$, sum $0$ against $\ge1$. The cluster identities of 3(a) and 3(b) hold as sealed. The exponent drops from $b^*(|T''|)$ to $b^*(|T''|-|T'|)$, and in the last case $g_{T''}^H=c_{l''}\tau_{l''}$ is nowhere zero, while $g_{T''}^H=0$ on the pure cell by `S3855`.

## Evidence

`attacks/round35-repair/W2-D-note.md#sec-6`; `attacks/round35-repair/referee-R10.md`, section S2961.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 3 of S2961.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: the proof in W2-D-note section 6 gets the cluster identities by additivity; S2622 is not invoked.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R01.md`): Minor. Identities are additivity; Kraft line is the support bound on $g_{T''\setminus T'}$ against S3855 at $T''$. The support bound is sealed in no `uses` card; it needs S2303, S2620, S2781. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
