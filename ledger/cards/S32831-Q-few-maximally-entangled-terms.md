---
id: S32831
aliases: [S32831]
kind: question
title: are there a >= 3 and eps > 0 such that optimal decompositions of psi_{a,b} have at most (1/2 - eps) b terms of Schmidt rank 2^(a-1) across L|R? (gives lambda(a) > 1/2)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S32830]
assumes: []
concludes: []
related: [S0368, S32832, S32833, S32834, S0336]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound]
lean:
statement_sha: 54ec0d597d1645d9
---

## Statement

Are there $a\ge3$, $\varepsilon>0$ and $b_0$ such that every optimal decomposition $T$ of $\psi_{a,b}$ with $b\ge b_0$ has $|T_{\max}|\le(\frac12-\varepsilon)b$, with $T_{\max}$ the set of terms of Schmidt rank $2^{a-1}$ across $L\mid R$ as in [[S32830]]?

## Description

The open core at fixed $a$ after [[S32830]]. By [[S32833]] a positive answer at $a$ gives $\lambda(a)\ge\frac12+\frac{\varepsilon}{a-1+K_a}$ and slope above $\frac12$ for $\chi(D^n_2)$. At $a=3$ it is implied by [[S0368]] ([[S32834]]) and asks less: the entangled terms on two-point $L$-supports need not be bounded, only those with $L$-support $\{e_1,e_2,e_3,e_1+e_2+e_3\}$ and four pairwise orthogonal slices.

If $|T|=\lceil b/2\rceil+k$, all but $(a+K_a)k$ terms of $T$ are in $T_{\max}$, so the question asks to exclude near-optimal decompositions that are almost entirely maximally entangled across the cut. Such terms are invisible to sector counting on $L$ (their $L$-marginal group is $\langle Z_L\rangle$), to row counting (present in every row) and to the $L$-pigeonhole (no $L$-local symmetry), and on the $R$ side gain only through Paulis shared by their slice Lagrangians, which counting does not force. The unused constraint is the junk rows $x\in O_a\setminus E_a$, where $\sum_sc_s\sigma_s(x)=0$ and every maximally entangled term is present with a Pauli translate of its row slices. A first test is the pure class $T=T_{\max}$, equivalently $\sum_jc_jV_j=|w\rangle\langle W_a|$ for stabilizer isometries $V_j$ from the odd subspace of $L$ into $R$. Hand check: with the pairing decomposition of $W_b$ in one row (even $b$), the junk-row identity at $a=3$ already fails. NORM-BASED: such terms carry overlap at most $\frac{3a}2 2^{-(a-1)/2}$ with $\psi_{a,b}$ ([[S32835]]), so the question should get easier as $a$ grows, against a constant $a-1+K_a$ that grows like $4^a$.

Data: not checked. The profiles of the complete lists at $(3,4)$, $(4,4)$ do not record which terms of $T_E$ are full.

## Evidence

`attacks/round52-first-rungs/02-fixed-a-slope.md` (Section 2).

## History

- 2026-11-21 created in round 52 by line 02.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
