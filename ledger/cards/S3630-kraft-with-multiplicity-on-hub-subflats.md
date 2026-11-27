---
id: S3630
aliases: [S3630]
kind: lemma
title: Kraft sum on a hub subflat with multiplicity - excess paid by |T_deep(x)| - m on Ov_(m+1)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2940, S3629]
assumes: []
concludes: []
related: [S3270, S3268, S2944]
proofs: [attacks/round35-repair/succ-01-note.md#sec-7]
referees: [attacks/round37-referee/referee-R16.md]
superseded_by:
tags: [round35, ambient-subflat, kraft]
lean:
statement_sha: 6c234ee01fa052ed
---

## Statement

In the setting of S3629 with all $G_j$ non-empty,
$$\sum_{j=1}^r2^{-\mathrm{codim}_{F_0}(G_j)}\ \le\ 1+\frac1{2^{d_0}}\sum_{x\in F_0\cap\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})}\big(|T_{\mathrm{deep}}(x)|-m\big),$$
where $T_{\mathrm{deep}}(x)=\{l\in H_{\mathrm{deep}}:x\in A_l\}$.

## Description

Corrected Kraft clause of S3270. The sealed bound $1+|F_0\cap\mathrm{Ov}_{m+1}|/2^{d_0}$ drops the multiplicity and is false at multiplicity $>2$: three hyperplanes through one codimension-2 core give $\frac32>\frac54$. Here that example is an equality, $1+\frac14\cdot2$.

Proof. With $\mu(x)=|\{j:x\in G_j\}|$, double counting gives $\sum_j2^{-\mathrm{codim}}=2^{-d_0}\sum_{x\in F_0}\mu(x)$, and $\mu\le1+(\mu-1)_+$. If $\mu(x)\ge2$ then $x$ lies on $S$ and two further hubs, so $x\in\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$, and $\mu(x)\le|T_{\mathrm{deep}}(x)|-(m-1)$.

S3268 is the case $m=4$ in another form. S2944(2) is the identity behind it, with the sum over all of $H_{\mathrm{deep}}\setminus S$. No card uses S3270, so nothing needs re-pointing.

## Evidence

`attacks/round35-repair/succ-01-note.md` Section 7.

## History

- 2026-10-30 created in round 35 by agent succ-01, successor of the Kraft clause of S3270.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R16.md`): Correct. Double counting on $F_0$, with $\mu(x)\ge2$ forcing $S$ plus two distinct further hubs through $x$. Every step checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
