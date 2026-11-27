---
id: S0300
aliases: [S0300]
kind: definition
title: spanning number S(U), S(m); exponents c_T, c_sym, c_psi
status: stated
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001]
related: [S0006, S41570, S41809, S41810]
proofs: []
referees: []
superseded_by:
tags: [definition, Dicke, T-state, spanning]
statement_sha: 3f2dd8455e8cc067
lean: defined: Dicke.Common.SpanRank.stabRankSub, Dicke.Span.Sym.symSpace
---

## Statement

For a subspace $U\subseteq\mathbb C^{\mathbb F_2^m}$ the spanning number $S(U)$ is the least $r$ such that $U\subseteq\mathrm{span}(s_1,\dots,s_r)$ for stabilizer states $s_1,\dots,s_r$; $\mathrm{Sym}_m=\mathrm{span}\{\delta_{m,k}:0\le k\le m\}$ is the symmetric subspace of $m$ qubits, with $\delta_{m,k}=\sum_{|x|=k}|x\rangle$ the unnormalized layer indicator, and $S(m)=S(\mathrm{Sym}_m)$. For a nonzero vector $\psi$ on $d$ qubits, $c_\psi=\lim_m m^{-1}\log_2\chi(\psi^{\otimes m})$; $c_T$ is the case $\psi=|T\rangle$, and $c_{\mathrm{sym}}=\lim_m m^{-1}\log_2 S(m)$. The three limits exist and equal the corresponding infima over $m\ge1$ (Fekete), since $\chi(\psi^{\otimes m})$ and $S(m)$ are nondecreasing and submultiplicative. $h(n)$ denotes the number of ones in the binary expansion of $n$.

## Description

Conventions of the Dicke series (Note 0, Sections 4 and 5; Note 2, Proposition 4; Notes 1b and 1c, Proposition 1). All vectors are unnormalized, $\chi$ is invariant under nonzero scalars, and a postselected map (Cliffords, tensoring with stabilizer states, Pauli projectors $(\mathbb 1+\epsilon P)/2$, restrictions) never increases $\chi$ (Note 0, Lemma 1). $c_\psi$ is invariant under Clifford unitaries and under tensoring with stabilizer states, is $0$ for stabilizer states, and $c_{\Pi\psi}\le c_\psi$ for every postselected map $\Pi$ with $\Pi\psi\ne0$.

Liu and Zhou proved $c_T>0$ ([[S41570]]). The explicit lower bound is given in [[S41809]], and Qassim, Pashayan and Gosset give the upper bound $c_T\le \log_2(3)/4$ ([[S0006]]). The next goal is to improve the lower bound, with $c_T\ge 0.014$ as its first benchmark ([[S41810]]).

## Evidence

`writeup/series/00_notation.tex` (Sections 4 and 5), `writeup/series/02_spanning_middle_layer.tex` (Proposition 4), `writeup/series/01b_converse_transfer.tex` and `writeup/series/01c_all_states_transfer.tex` (Proposition 1 of each).

## History

- 2026-10-02 card created from the Dicke series (Notes 0, 1b, 1c, 2).
- 2026-11-27 Updated the description with the positivity theorem and the quantitative exponent goal.
