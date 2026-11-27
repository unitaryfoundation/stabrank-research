---
id: S33530
aliases: [S33530]
kind: lemma
title: optimal W decompositions are near-orthogonal - two terms are orthogonal or overlap in exactly the square root of the size of their common support
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33171]
assumes: []
concludes: []
related: [S33065, S33313, S33002, S33315, S33531, S33532]
proofs: [attacks/round52-first-rungs/30-adaptive-w-stability.md]
referees: [attacks/round52-first-rungs/35-referee-30.md]
superseded_by:
tags: [W-state, structure, gram, adaptive, NORM-BASED]
lean:
statement_sha: fb140ab72ca24172
---

## Statement

Let $m\ge2$ and let $S$ be a set of $\lceil m/2\rceil$ stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$. Write each $t\in S$ as $\omega_t\mathbf 1_{A_t}i^{q_t}$ with $|\omega_t|=1$, $A_t$ an affine flat and $q_t$ a $\mathbb Z_4$-valued quadratic function on $A_t$, and let $L_t$ be its Lagrangian. For distinct $t,t'\in S$: (a) no Hermitian Pauli operator with nonzero $X$-part has eigenvalue $\epsilon$ on both $t$ and $t'$ for the same sign $\epsilon$; (b) either $\langle t,t'\rangle=0$, or $L_t\cap L_{t'}$ consists of $Z$-type elements only and $|\langle t,t'\rangle|=|A_t\cap A_{t'}|^{1/2}$. In particular $|\langle t,t'\rangle|\le2^{-\max(\dim A_t,\dim A_{t'})/2}\|t\|\|t'\|$.

## Description

Section 1.2 (Lemma 1) of the route file. (a): the projector onto the other eigenspace would kill both terms, while every Pauli projector with nonzero $X$-part leaves $W_m$ with rank at least $\lceil m/2\rceil-1$ (the step of `writeup/wstate/main.tex` Lemma `lem:xsparse`, with S33171 for the origin branch). This is the case $K=0$ of S33065(i). (b): the Gauss sum of the phase ratio on $B=A_t\cap A_{t'}$ has modulus $2^{\dim B/2}\cdot|R|^{1/2}$ or $0$, where $R$ is the radical; $R$ equals the $X$-projection of $L_t\cap L_{t'}$; non-orthogonal states have equal signs on $L_t\cap L_{t'}$, so (a) forces $R=0$. The adaptive element is the choice of the Pauli from the common stabilizer of the chosen pair. The bound is dimension-favourable: high-dimensional terms are nearly orthogonal. This is the input to the Gram arguments S33531 and S33532. Checks: the $W_4$-block terms are orthogonal; the two dimension-$4$ terms of the $5$-gadget (S33000) attain equality ($|5-10+1|=4=|O_5|^{1/2}$).

## Evidence

`attacks/round52-first-rungs/30-adaptive-w-stability.md`, Section 1.2.

## History

- 2026-11-22 created in round 52 (wave 3) by line 30.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/35-referee-30.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
