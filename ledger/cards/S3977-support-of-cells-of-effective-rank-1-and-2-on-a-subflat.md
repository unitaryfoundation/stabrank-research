---
id: S3977
aliases: [S3977]
kind: lemma
title: Support law for effective phase rank 1 and 2 on any subflat with complex coefficients
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S3970, S3972]
assumes: []
concludes: []
related: [S3161, S3163, S2781]
proofs: [attacks/round35-repair/W2-J-note.md#sec-3]
referees: [attacks/round36-referee/referee-N33.md]
superseded_by:
tags: [round35, Dicke, effective-rank, quarter-support]
lean:
statement_sha: 85665e184c0480e0
---

## Statement

In the setting of [[S3970]], let $\rho:=\rho_{\mathrm{eff}}(T,F)$ and $d:=\dim F$, and let $\hat c_{T,l}$ be the coefficients of [[S3972]].

1. If $\rho=1$, then $g_T^H$ has no zero on $F$.
2. If $\rho=2$, with $I_F(T)=\{l_1,l_2\}$, then $|\{x\in F:g_T^H(x)\ne0\}|\ge2^{d-2}$, and $g_T^H$ has no zero on $F$ unless $\hat c_{T,l_2}/\hat c_{T,l_1}\in\mu_4$.

## Description

The first sentence of [[S3161]](3), generalised from $A_T$ to a subflat and made independent of the coefficient field. S2781(3) is stated for $c_l\in\mathbb Q(i)$, and S3161(3) only on $A_T$, while the proof of [[S3163]](2) applies them to complex $\hat c$ on a subflat $F$. This is the two-line repair recorded by referee R18 at S3163; it is the card S3163 should cite for $\rho\le2$.

For $\rho=2$ the zero set is one atom $\{\overline{\tau_{l_1}}\tau_{l_2}=-\hat c_{T,l_1}/\hat c_{T,l_2}\}$ of a non-constant relative phase, of density at most $3/4$.

## Evidence

`attacks/round35-repair/W2-J-note.md` Section 3; `attacks/round35-repair/referee-R18.md`, S3163.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of the first sentence of S3161(3).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N33.md`): Correct. $\rho=1$: unit times nonzero constant. $\rho=2$: $\psi$ non-constant, zeros are one level set of $\psi$; split on $\lambda$ non-constant or constant, Reed-Muller degree 2 gives $2^{d-2}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
