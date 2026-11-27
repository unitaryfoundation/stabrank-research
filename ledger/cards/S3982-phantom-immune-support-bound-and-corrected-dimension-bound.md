---
id: S3982
aliases: [S3982]
kind: theorem
title: Phantom-immune active-cell support bound and dimension bound under the T* hypothesis of downward induction
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3970, S3973, S3980, S4031, S4090]
assumes: []
concludes: []
related: [S3164]
proofs: [attacks/round35-repair/W2-J-note.md#sec-5]
referees: [attacks/round36-referee/referee-N91.md]
superseded_by:
tags: [round35, Dicke, unit-modulus-indicator, downward-induction]
lean:
statement_sha: 5dcecf6b3f623077
---

## Statement

In the setting of [[S3970]], let $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k\ne\emptyset$, $d:=\dim A_T$, $\rho:=\rho_{\mathrm{eff}}(T)$. For $l'\in H\setminus T$ with $A_T\cap A_{l'}\ne\emptyset$ put $T'_{l'}:=\overline{T\cup\{l'\}}^H$, and let $\mathcal N_{\mathrm{vis}}(T)$ be the set of those $l'$ with $\mathrm{supp}_{A_T}(P_T^{\in\mu_4})\cap A_{T'_{l'}}\ne\emptyset$. Then

1. $2^{d-3(\rho-1)}\le|\mathrm{supp}_{A_T}(P_T^{\in\mu_4})|\le D_k(d)+|A_T\cap U_{\le T_*}|+\sum_{l'\in\mathcal N_{\mathrm{vis}}(T)}|A_{T'_{l'}}\cap\mathrm{supp}_{A_T}(P_T^{\in\mu_4})|$.
2. Let $\mu_0\ge|T|$ and let $d_{\mathrm{cut}}$ be as in [[S4031]](2). If $2^{T_*-2}>D_k(d_{\mathrm{cut}}(1)+1)$ and $\dim A_{T'_{l'}}\le d_{\mathrm{cut}}(|T|+1)$ for all $l'\in\mathcal N_{\mathrm{vis}}(T)$, then
$$d\le d_{\mathrm{cut}}(|T|+1)+3(\rho-1)+\lceil\log_2M\rceil+2\le d_{\mathrm{cut}}(|T|).$$

## Description

Clause (3) of [[S3164]] with the hypothesis restored. The sealed card asserts the dimension bound without $2^{T_*-2}>D_k(d_{\mathrm{cut}}(1)+1)$, which route 44 Theorem 5.1(3) and S2622(2) both have. Without it the term $D_k(d)$ cannot be absorbed: the inequality in (1) is vacuous when $k\ge d/2$ and $\rho\ge2$. Referee R18 found no counterexample to the sealed form, so whether it is false is unknown; it is unproved. This card states what is proved.

The role of the indicator: phantom supersets of the types in [[S3981]] are not in $\mathcal N_{\mathrm{vis}}(T)$, so they impose nothing, however large their flats.

## Evidence

`attacks/round35-repair/W2-J-note.md` Section 5, which writes out the calculation the route calls immediate.

## History

- 2026-10-30 created in round 35 by agent W2-J as corrected form of S3164(3).
- 2026-10-30 attacks/round35-repair/W3-A-report.md: the Statement and W2-J-note section 5 use only the recursion for $d_{\mathrm{cut}}$; S4031(2) has that definition, so the sealed reference stays meaningful.
- 2026-10-30 attacks/round36-referee/Z2-report.md: the term $D_k(d)$ of clause 1 is S2420(1), which stands; re-pointed to S4090.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N91.md`): Correct. Clause 1 is S3980 plus S2621(1) and S4090(1). Clause 2: every inequality of note section 5 rechecked, both branches of $D_k(d)<2^{b-1}$, and $\rho\le|T|$ with the S4031 recursion. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
