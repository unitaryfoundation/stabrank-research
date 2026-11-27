---
id: S38411
aliases: [S38411]
kind: conjecture
title: Conj IR'_m - capped and windowed form of IR_m - families for W_m^(x)j with chi > m^(5/4) and fewer than min((1+delta) chi, m^(2+eps)) members have a Pauli coherent on more than 5 delta chi members
status: stated
priority: parked
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38255]
assumes: []
concludes: []
related: [S38256, S38412, S38410, S38414, S38190, S37700]
proofs: []
referees: []
superseded_by:
tags: [W-state, tower, twist, re-signing, incoherence, open]
lean:
statement_sha: 5dafe609484a41de
---

## Statement

There are $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for every integer $m\ge m_0$, every integer $j$ with $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ and $\Psi=W_m^{\otimes j}$ with $\chi(\Psi)>m^{5/4}$, every $\mathcal G$-reduced re-signing family $T$ of width $m$ for $\Psi$ (definitions in S38255) with $|T|<\min\{(1+\delta)\chi(\Psi),\,m^{2+\epsilon}\}$ admits distinct $j',k\in C$ and a Pauli $Q$ on $R$ with
$$\big|\{t\in T:\ \langle e_{j'}|_Ct\ne0\ne\langle e_k|_Ct,\ \langle e_k|_Ct\parallel Q\langle e_{j'}|_Ct\}\big|\ >\ 5\delta\,\chi(\Psi).$$

## Description

The weakest form of S38256 that still gives TG$'$ (S38190): S38412 (with S37700 below $m^{5/4}$). S38256 implies it with the same constants (if $\chi(\Psi)\ge m^{2+\epsilon}$ no family has fewer than $m^{2+\epsilon}$ members, since the $e_1$-slices of a family decompose $\Psi$). It drops the two parts of S38256 that TG$'$ does not need: low heights (where S37700 already gives TG$'$) and the crossing step (families of size $\ge m^{2+\epsilon}$).

Restatement check. (1) Not TG$'$: families are junk-relaxed; the junk-free version is equivalent to the corresponding TG-type statement by S38251(d), so incoherence carries information only for junk-relaxed families. (2) Not vacuous: satisfiable hypotheses (e.g. $\{|{+}\rangle^{\otimes m}\otimes s\}$ for an optimal decomposition $\{s\}$, coherent with $Q=I$); holds automatically with $Q=I$ when $\sum_t(2^{-r_t}(n_t/m)^2-\frac1{m-1})>5\delta\chi(\Psi)$. (3) Uniform-in-$\Psi$ versions would give exponential bounds on $\chi(T^{\otimes N})$. (4) Two known free-re-signing risks, neither excluded: Pauli symmetries of sub-sums (S38256 (4)) and symmetries of $\Psi$ acting termwise as Paulis (S38414), e.g. permutations inside a block acting on terms that are symmetric on that block; the latter lives where terms of full support on a block are allowed by S2303, the top of the window.

## Evidence

`attacks/round58-tower-growth/05-referee-01.md`, §1.5 and §1.6.

## History

- 2026-11-23 created in round 58 by the referee of line 01 (file 05).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
