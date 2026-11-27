---
id: S33624
aliases: [S33624]
kind: question
title: is tau_3(l) >= (3/2 + eps) l - C, i.e. does W_3 times a generic weighted W_l need more than (3/2 + eps) l stabilizer terms (conjectured value 2l)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33622, S33623]
related: [S33625, S33344, S33342, S33460, S32802]
proofs: []
referees: []
superseded_by:
tags: [W-state, genericity, pencil, question]
lean:
statement_sha: b5b2af3c8bd7193b
---

## Statement

Are there $\varepsilon>0$ and $C$ such that for every $\ell$ and all $t_1,\dots,t_\ell$ algebraically independent over $\mathbb Q(i)$, $\chi\big(W_3\otimes\sum_{i=1}^\ell t_i|e_i\rangle\big)\ge(\frac32+\varepsilon)\ell-C$? Equivalently ([[S33623]](a)), is $\tau_3(\ell)\ge(\frac32+\varepsilon)\ell-C$?

## Description

The pencil form of R1 for decompositions with block symmetry. A yes gives R1 in the class of decompositions of $\psi_{3,3\ell}$ by $\mathrm{Sym}(3)^\ell$-invariant terms (reduction S33625). That class contains the block construction, so it is not a small class. Known: $\ell+1\le\tau_3(\ell)\le2\ell$, and $\tau_3(\ell)=2\ell$ for $\ell\le2$. Conjecture: $\tau_3(\ell)=2\ell$, which would give that class a slope of at least $\frac23$.

Compared with [[S33344]] (pencil $\mathbb C^2\otimes W_b$ on the $L$ side), here the pencil is $\ell$-dimensional on the $R$ side, and the question asks for a factor above $\frac32$ over the dimension bound $\ell$.

Why it is hard. The step $\tau(\ell)\ge\tau(\ell-1)+2$ follows from any map that sends the pencil onto an $(\ell-1)$-pencil and kills a term. Coordinate restrictions and the projections $\frac12(1\pm Q)$, with $Q$ a Pauli on the $R$ side whose $X$-part has weight $2$, are such maps. A term escapes all of them if its $R$-support lies in no coordinate half-space and its $R$-local stabilizer has no element with $X$-part of weight $2$: the Schmidt-rank-4, high-dimension terms of [[S32802]], now on the $R$ side. A proof must use span or rigidity arguments (as in [[S33460]]) rather than kill counts.

## Evidence

`attacks/round52-first-rungs/33-span-symmetrisation.md`, Proposition 33.4, Reduction 33.5, Section 2.

## History

- 2026-11-22 created in round 52 by line 33.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
