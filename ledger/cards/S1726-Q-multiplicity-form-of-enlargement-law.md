---
id: S1726
aliases: [S1726]
kind: question
title: Q - multiplicity form of the enlargement law - relaxed exponent at most C0 log2(2 mu) at dimension (nM)^C, mu the least multiplicity of a stabilizer basis
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0741]
related: [S0828, S1722, S1723, S0991, S0125, S0743, S0986]
proofs: []
referees: [attacks/round30-structure/14-referee-06.md]
superseded_by:
tags: [question, relaxed, enlargement, multiplicity, log-law, round30]
statement_sha: d758635149ca2b61
---

## Statement

For a stabilizer-spanned $V$ let $\mu(V)$ be the least multiplicity $\max_x\#\{s\in B:x\in\mathrm{supp}\,s\}$ over stabilizer bases $B$ of $V$. Are there constants $C,C_0\ge1$ such that every stabilizer-spanned $V$ of dimension $M$ on $n$ qubits lies in a stabilizer-spanned $V'$ with $\dim V'\le(nM)^C$ and $\varpi^{e}L_V\subseteq L_S(V')$, $e=\lceil C_0\log_2(2\mu(V))\rceil$?

## Description

Interpolates between what is proved and what is conjectured. Since $\mu(V)\le M$ and $\varpi^eL_V\subseteq L_S(V')$ persists for larger $e$, a yes implies the logarithmic law [[S0828]] with the same constants. On each class $\mu(V)\le\mu_0$ it holds with exponent $0$ and $C=3\mu_0$ ([[S1722]], [[S1723]]); this is evidence at every fixed bound, not the uniform statement. The tensor towers are the only known candidates for depth that survives polynomial enlargement: if [[S0991]] holds, their product vectors have superpolynomial exponent-$0$ cost when $m=r=\sqrt{n/2}$. They have $\mu=M=2^m$: for half-rank $r\ge2$ every stabilizer state in the span has full support, because a flat that is a union of product atoms meets each one-block slice in a flat union of level sets, hence in the whole block flat (referee route 14). Their presented depth is $2m=2\log_2M$ ([[S0125]]), allowed with $C_0=2$. A natural route: split a span into pieces of multiplicity $\le2\mu$ glued along few levels (each halving of multiplicity paid by $O(1)$ levels of depth), with the atoms of [[S1722]] at the bottom; the exchange rate of the division lemma ([[S0986]]) is the wrong tool, since it converts depth into dimension exponentially.

## Evidence

`attacks/round30-structure/06-log-enlargement.md` Section D, "What is left of S0828".

## History

- 2026-10-10 created in round 30 by route 06.
- 2026-10-10 checked by round 30 route 14 (`attacks/round30-structure/14-referee-06.md`). The question is well posed: $\mu(V)\le M$, and a larger $e$ only weakens the inclusion, so a yes gives S0828. Description sharpened in two places, replacing "At bounded $\mu$ it holds with exponent $0$ ... have $\mu=M=2^m$":
  - At bounded $\mu$ the result holds with $C=3\mu_0$ on each class $\mu\le\mu_0$. This is not the uniform statement.
  - $\mu(V)=M$ for towers of half-rank $\ge2$, with the slice argument (every stabilizer state of the span has full support).

  Stays stated.
- 2026-10-10 round 30 route 15 (refereed by route 21): proved on quadric towers with C=1, C0=2 ([[S1904]]), on products of bounded-multiplicity factors in terms of mu_B ([[S1903]]), and under full local ratio images ([[S1905]]); reduced to cell closure [[S1908]] and tower multiplicity [[S1907]] under [[S1906]].
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
