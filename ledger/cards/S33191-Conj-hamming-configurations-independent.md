---
id: S33191
aliases: [S33191]
kind: conjecture
title: Hamming configurations, corrected - for all large n some optimal decomposition of delta_{n,2} has four terms with commuting Lagrangian elements whose independent X-parts restrict to a Hamming code on seven qubits
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S33096, S33190, S33192, S33193, S32867, S32866]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, lower-bound, open, row-step]
lean:
statement_sha: 445b295d52245ae0
---

## Statement

There is $n_0$ such that for every $n\ge n_0$ some set $T$ of $\chi(D^n_2)$ stabilizer states with $\sum_{|x|=2}|x\rangle\in\operatorname{span}T$ contains distinct $s_1,\dots,s_4$ and pairwise commuting Hermitian Pauli operators $\sigma_1,\dots,\sigma_4$ with $\sigma_is_i=\pm s_i$, whose $X$-parts $u_1,\dots,u_4$ satisfy: for some $7$-set $P\subseteq[n]$ and every nonempty $S\subseteq\{1,2,3,4\}$, the vector $\sum_{i\in S}u_i$ has at least three ones in $P$.

## Description

Corrects [[S33096]], whose condition ("every nonzero $u$ in the span") allows $u_1=\dots=u_4$, i.e. four terms sharing one direction; such data carry no kill certificate (see [[S33190]], counterexample to [[S33095]] at $n=5$). Here the $u_i$ are independent and $u_1|_P,\dots,u_4|_P$ span a $[7,4,3]$ code, which is a Hamming code. By [[S33190]] the conjecture gives $\chi(D^n_2)\ge\chi(D^{n-7}_2)+4$ for $n\ge n_0$, hence slope $\ge\frac47$ ([[S33192]]), hence R2 ([[S32867]]) and [[S32866]]. Any $(m,k)$ with $2k>m$ in place of $(7,4)$ suffices. The content is four different terms with pairwise commuting Lagrangian elements whose $X$-parts are independent on $P$; the high-rate analogue at $W_3\otimes W_b$ fails ([[S33193]]). No known value contradicts it.

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Sections 1.6-1.8 and 2; `attacks/round52-first-rungs/21-referee-12.md`, Section 6.

## History

- 2026-11-21 created in round 52 (wave 2) by referee line 21 as the corrected form of [[S33096]] (proposed: `superseded_by: S33191` on S33096).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
