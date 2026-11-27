---
id: S3820
aliases: [S3820]
kind: lemma
title: Deep 3-cell relative phase lock at every gap with general units - gap 1 forces plus or minus i zeta_0
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S4080]
assumes: []
concludes: []
related: [S2602, S2344, S2784, S2922]
proofs: [attacks/round35-repair/W2-C-note.md#s3820]
referees: [attacks/round37-referee/referee-R06.md]
superseded_by:
tags: [2-adic, 3-cell, phase-locking, outside-layer, successor]
lean:
statement_sha: 0b5fce2e29afdb98
---

## Statement

In the setting of [[S2240]], let $T=\{l_1,l_2,l_3\}\subseteq H_{\mathrm{deep}}$ have $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$, ordered so that $e_1\ge e_2\ge e_3$ with $c_{l_r}=\varpi^{-e_r}u_r$, $u_r\in R^\times$. Then $e_1=e_2=:e>e_3$ by [[S2401]](1); put $\Delta:=e-e_3$. Suppose $e\ge e_{\mathrm{sh}}+3$, and let $\zeta_0\in\mu_4$ be the unique root with $u_1+u_2\zeta_0\equiv0\pmod{\varpi^3}$. Then at every $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, the phase $\zeta_{12}(x):=\bar\tau_{l_1}(x)\tau_{l_2}(x)$ satisfies:
1. $\zeta_{12}(x)\in\{i\zeta_0,-i\zeta_0\}$ if $\Delta=1$;
2. $\zeta_{12}(x)=-\zeta_0$ if $\Delta=2$;
3. $\zeta_{12}(x)=\zeta_0$ if $\Delta\ge3$.

## Description

Corrected form of the 3-cell clauses of the refuted [[S2602]]. The root said $\{\zeta_0,-\zeta_0\}$ at $\Delta=1$, which is the complement of the true set: $\Delta=1$ forces valuation exactly $1$. Counterexample in `attacks/round35-repair/referee-R07.md` ($n=2$, $k=1$).

The rest of the root needs no new card. The reduction of a unit sum mod $\varpi$ and the even top multiplicity are [[S2400]](1) and [[S2344]](1). The profile $e_1=e_2>e_3$ is [[S2401]](1).

New relative to [[S2401]]: clause 2 holds at $e=e_{\mathrm{sh}}+3$. [[S2401]](3) gets one atom only for $e_3\ge e_{\mathrm{sh}}+2$. Clauses 1 and 3 are [[S2401]](4) and (2). At the normalized units of [[S2342]], $\zeta_0=-1$, and this is the form in [[S2922]](2) and [[S2784]](2).

## Evidence

Proof: `attacks/round35-repair/W2-C-note.md`, section S3820. Route 16 Lemma 2.1(3) has the display; its bullet $\Delta=1$ has the slip.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2602.
- 2026-10-30 attacks/round36-referee/Z1-report.md: profile, now S4080(1). S4080(3) now also has its clause 2, so that claim of newness lapses.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R06.md`): Correct. Multiply the S2240(1) congruence by $\varpi^e\bar\tau_{l_1}$; the valuations $\ge3$, $2$, $1,1$ of $u_1+u_2\zeta$ on $\mu_4$ decide each gap. Hierarchy is S4080(1). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
