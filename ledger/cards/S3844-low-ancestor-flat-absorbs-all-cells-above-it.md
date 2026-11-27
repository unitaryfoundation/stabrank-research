---
id: S3844
aliases: [S3844]
kind: lemma
title: A low ancestor flat A_S absorbs every cell above S at capacity D_k(dim A_S)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2940]
assumes: []
concludes: []
related: [S2947, S2803, S3267, S3278]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md#thm-51]
referees: [attacks/round36-referee/referee-N31.md]
superseded_by:
tags: [low-pair-absorption, low-triple-absorption, successor]
lean:
statement_sha: 78b0fa3220ef394f
---

## Statement

In the setting of `S2940`, let $S\subseteq H_{\mathrm{deep}}$ with $|S|\ge2$ and $A_S\ne\emptyset$. Then every $T\subseteq H_{\mathrm{deep}}$ with $T\supsetneq S$ satisfies $\Omega_T^\circ\subseteq A_T\subseteq A_S$, and $F_*(T,a)\subseteq A_S$ for every $a\in W_T$ with $\Omega_{T,a}^\circ\ne\emptyset$. Hence the single flat $A_S$ covers $\bigcup_{T\supsetneq S}\Omega_T^\circ$ at capacity $h_{A_S}(k)=D_k(\dim A_S)$, with $D_k$ as in `S0041`.

## Description

Clauses 1 ($|S|=2$) and 2 ($|S|=3$) of S2947, in one statement. They are containments and were never at fault. The only change is that $D_k$ is pinned to S0041, the dimension of $\mathrm{RM}(k,A_S)$: with the formula of S2345, which route 33 section 7 reads into it, the equality $h_{A_S}(k)=D_k(\dim A_S)$ is false (R08). A low pair absorbs $\binom{M}{4}+\binom M3$ cells into one flat, a low triple $\binom M4$ cells into one flat.

Clause 3 of the root is false as sealed; its corrected form is S3845.

## Evidence

Route 33 Theorem 5.1(1)-(2); `attacks/round35-repair/referee-R08.md`, section S2947.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clauses 1 and 2 of S2947.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N31.md`): Correct. Containments are set theory; $F_*(T,a)\subseteq A_{T,a}\subseteq A_T\subseteq A_S$. $h_{A_S}(k)=\dim\mathrm{RM}(k,\dim A_S)=D_k(\dim A_S)$ with the S0041 formula. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
