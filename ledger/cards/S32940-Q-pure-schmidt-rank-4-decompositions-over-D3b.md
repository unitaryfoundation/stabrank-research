---
id: S32940
aliases: [S32940]
kind: question
title: pure case over D(3,b) - do decompositions of psi_{3,b} into Schmidt-rank-4 terms of D(3,b), equivalently sums of N Clifford encoders equal to 2|W_b><W_3|, force N >= (1/2 + eps) b?
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0326, S32800]
related: [S32807, S32803, S32805, S32804, S0317, S0321]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound, entangled-terms]
lean:
statement_sha: bf26235f9b586c95
---

## Statement

Let $\mathcal O=\operatorname{span}\{|e_1\rangle,|e_2\rangle,|e_3\rangle,|111\rangle\}$. Is there $\varepsilon>0$ such that every decomposition $T\subseteq\mathcal D(3,b)$ of $\psi_{3,b}=W_3\otimes W_b$ ([[S0326]]) all of whose terms have reduced state of rank $4$ on the three $W_3$ qubits has $|T|\ge(\frac12+\varepsilon)b-O(1)$? Equivalently: if $J_1,\dots,J_N$ are isometries from $\mathcal O$ onto $4$-dimensional stabilizer codes inside the $(-1)$-eigenspace of $Z_R$ on $b$ qubits that map Paulis of $\mathcal O$ to Paulis by conjugation, and $\sum_\nu c_\nu J_\nu=2|W_b\rangle\langle W_3|$ on $\mathcal O$, is $N\ge(\frac12+\varepsilon)b-O(1)$?

## Description

Replaces the proposed card S32807 of round 52 line 01, whose first form omitted $Z_L$- and $Z_R$-oddness. Without them its "equivalently" fails: a stabilizer state with rank-4 reduced state on $L$ need not be $Z_L$-odd. Projecting a general pure decomposition into $\mathcal D(3,b)$ can lower Schmidt ranks, so the general form implies this one but the converse is not shown.

Over $\mathcal D(3,b)$ the two forms are equivalent, through $s=\frac12\sum_{x}|x\rangle\otimes J_s|x\rangle$. A term gives a Clifford encoder by the partner argument of [[S32803]]. An encoder gives a stabilizer state fixed by $-Z_L$, by the $b-2$ code stabilizers, and by four signed products $Q_a\otimes Q'_a$. The proof is in the pointer, Section 5.

This is the cleanest test case of [[S32805]] (which is equivalent to [[S32804]]). [[S32804]] implies it trivially; the converse is unknown. Known: pure terms need $b\ge3$, and then $N\ge\lceil b/2\rceil+1$ ([[S0317]]); at $b=3$, $N\ge4$ by [[S0321]] alone. Bras on $L$ never kill such terms, so a proof must work on $R$.

## Evidence

`attacks/round52-first-rungs/06-referee-01.md`, Section 5; `attacks/round52-first-rungs/01-lambda3-entangled.md`, Section 2 (Q4-pure).

## History

- 2026-11-21 created in round 52 by referee line 06, as the corrected form of the proposed card S32807 (which should not be adopted).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
