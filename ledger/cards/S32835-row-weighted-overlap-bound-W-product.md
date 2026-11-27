---
id: S32835
aliases: [S32835]
kind: proposition
title: NORM-BASED - a unit stabilizer state present in m rows of psi_{a,b} has overlap at most 3m/(2 sqrt|A_s|) <= 9/4; maximally entangled terms at most (3a/2) 2^(-(a-1)/2)
status: refereed
priority: normal
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0032, S32830]
assumes: []
concludes: []
related: [S0345, S4461, S32831]
proofs: [attacks/round52-first-rungs/02-fixed-a-slope.md]
referees: [attacks/round52-first-rungs/05-referee-02.md]
superseded_by:
tags: [W-state, fidelity, NORM-BASED]
lean:
statement_sha: a09b57d42f6f5d89
---

## Statement

Let $a\ge1$, $b\ge3$, and let $\hat s$ be a unit stabilizer state on $a+b$ qubits with $L$-support $A_s\subseteq\mathbb F_2^a$ (the set of $x_L$ over its support), meeting $\{e_1,\dots,e_a\}$ in $m$ points. Then $|\langle\psi_{a,b}|\hat s\rangle|\le\frac{3m}{2\sqrt{|A_s|}}\le\frac{3m}2\,2^{-(m-1)/2}\le\frac94$, and $|\langle\psi_{a,b}|\hat s\rangle|\le\frac{3a}2\,2^{-(a-1)/2}$ when $\hat s$ has Schmidt rank $2^{a-1}$ across $L\mid R$ and $\hat s\in\mathcal D(a,b)$. Hence every decomposition $\psi_{a,b}=\sum_sc_s\hat s$ into unit stabilizer states satisfies $\sum_s|c_s|\frac{3m_s}{2\sqrt{|A_s|}}\ge ab$.

## Description

Proposition 5 of `02-fixed-a-slope.md`. The overlap is a sum over the $m$ rows of $\langle W_b|\text{slice}\rangle$; each slice is a stabilizer state of norm $|A_s|^{-1/2}$, and $F(W_b)=9/(4b)$ ([[S0032]]) bounds each term by $\frac32|A_s|^{-1/2}$. Affine independence of unit vectors gives $|A_s|\ge2^{m-1}$; the maximum over $m$ is at $m=3$, which recovers $F(W_a\otimes W_b)\le\frac{81}{16ab}$ for $a,b\ge3$. Per unit coefficient a maximally entangled term ([[S32830]]) carries at most $\frac{4a}{3\cdot2^{(a+1)/2}}$ of the best ($1$ at $a=3$, $0.375$ at $a=9$). So decompositions made mostly of such terms need $\ell_1$ mass exponential in $a$ and Gram matrices with $\lambda_{\min}=O(a2^{-a})$. Exponentially small Gram eigenvalues occur ([[S4461]]), so this alone does not bound $|T_{\max}|$ ([[S32831]]).

## Evidence

`attacks/round52-first-rungs/02-fixed-a-slope.md` (Section 1.4).

## History

- 2026-11-21 created in round 52 by line 02; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/05-referee-02.md (fixes listed there).
