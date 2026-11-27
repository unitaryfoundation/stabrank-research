---
id: S4040
aliases: [S4040]
kind: lemma
title: Bad locus of the full-support deep sum lies in the low and proper pieces on a flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2880, S3797]
assumes: []
concludes: []
related: [S2883, S3880, S2882]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-3, attacks/round35-repair/referee-X2.md]
referees: [attacks/round36-referee/referee-N33.md]
superseded_by:
tags: [round35, Dicke, subflat-closure, bad-locus]
lean:
statement_sha: 54fcedd434869fc2
---

## Statement

In the notation of [[S3797]], for every affine flat $F$ with $\dim F>T_*$,
$$B_{\mathrm{full}}^{\mathrm{bad}}(F)\subseteq U_{\le T_*}(F)\cup\bigcup_{l\in F_{\mathrm{prop}}^{\mathrm{deep}}(F)}(A_l\cap F).$$

## Description

The inclusion of S2883(1), on its own card. S2883 is refuted for clause (2) and its clause (1) stands (`attacks/round35-repair/referee-X2.md`). The degree and emptiness parts of S2883(1) are S3880, in sharper form; S3880's proof needs this inclusion and no other part of S2883.

Proof. Let $x\in F$ lie outside the right side. An active piece at $x$ has $\dim(A_l\cap F)>T_*$, or it would be in $L(F)$; so it is in $H$. A deep active piece is then in $F_{\mathrm{full}}^{\mathrm{deep}}(F)$, since the proper ones are excluded. So $g_{\mathrm{full},F}^{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)-\sum_{l\ \mathrm{shallow},\,x\in A_l}c_l\tau_l(x)\in\varpi^{-e_{\mathrm{sh}}}R$.

## Evidence

- `attacks/round31-argon/30-telescoping-coset-hub-elimination.md`, Theorem 3.2(1), first sentences of the proof.
- `attacks/round35-repair/referee-X2.md`, section S2883: route step checked.

## History

- 2026-10-30 created in round 35 by agent W3-B, successor of the inclusion in S2883(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N33.md`): Correct. Off the right side every active piece is high and every active deep piece is full-support, so $g_{\mathrm{full},F}^{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)-\text{shallow sum}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
