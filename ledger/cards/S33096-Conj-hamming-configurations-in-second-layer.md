---
id: S33096
aliases: [S33096]
kind: conjecture
title: Hamming configurations - for all large n some optimal decomposition of delta_{n,2} has four terms with commuting Lagrangian elements whose X-parts span a Hamming code on seven qubits
status: deprecated
priority: high
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S33095, S33097, S33098, S32867, S32866, S32865]
proofs: []
referees: []
superseded_by: S33191
tags: [Dicke, second-layer, lower-bound, open, row-step]
lean:
statement_sha: d8ce1173abbf4ef8
---

## Statement

There is $n_0$ such that for every $n\ge n_0$ some set $T$ of $\chi(D^n_2)$ stabilizer states with $\sum_{|x|=2}|x\rangle\in\operatorname{span}T$ contains distinct $s_1,\dots,s_4$ and pairwise commuting Hermitian Pauli operators $\sigma_1,\dots,\sigma_4$ with $\sigma_is_i=\pm s_i$, whose $X$-parts $u_1,\dots,u_4$ satisfy: for some $7$-set $P\subseteq[n]$, every nonzero $u\in\operatorname{span}_{\mathbb F_2}\{u_1,\dots,u_4\}$ has at least three ones in $P$.

## Description

A $(7,4)$-configuration in the sense of [[S33095]]; by that lemma it gives $\chi(D^n_2)\ge\chi(D^{n-7}_2)+4$, so the conjecture implies slope $\ge\frac47$ ([[S33097]]), hence R2 ([[S32867]]) and [[S32866]]. Any $(m,k)$-configuration with $2k>m$ in place of $(7,4)$ suffices. It is a statement about commuting kills by different Paulis, not about one Pauli in two Lagrangians. Evidence either way is thin: no known value contradicts $\chi(D^n_2)\ge\chi(D^{n-7}_2)+4$, and no linear upper bound on $\chi(D^n_2)$ is known (a family with $\chi(D^n_2)\le cn$, $c<\frac47$, would refute it); the analogous high-rate statement at $W_3\otimes W_b$ is false ([[S33098]]), so a proof must use what $\delta_{n,2}$ has and $W_3\otimes W_b$ lacks. Heuristic, not proved: terms of large dimension (the bulk, by [[S32863]]) should have direction spaces projecting onto many $7$-sets, so the $X$-part condition alone looks easy; the content is pairwise commutation across four different terms.

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Sections 1.6–1.8 and Section 2.

## History

- 2026-11-21 created in round 52 (wave 2) by line 12.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S33191 (referee).
