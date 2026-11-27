---
id: S0685
aliases: [S0685]
kind: conjecture
title: Conj every stabilizer span is Clifford-equivalent to a lattice-trivial span
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0684]
assumes: []
concludes: []
related: [S0686, S0687, S0426]
proofs: []
referees: []
superseded_by:
tags: [conjecture, 2-adic, qubits, Clifford]
lean:
statement_sha: 4d646769386400cf
---

## Statement

For every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ there is a Clifford unitary $C$ with $L_S(CV)=L_{CV}$, i.e. $h_0(V)<\infty$ in the notation of [[S0684]].

## Description

With S0684 it gives $a_{\max}(V)\le2n$ (reduction S0686), which route 03's two-strand chains approach to within $2\lceil\log_2n\rceil+4$. Evidence: $V_4$, $R_3$, $V_2$, the two-strand chain at $L=1$, all $3$-qubit spans with $a_{\max}\ge2$ found in random samples ($245$ four-dimensional $\mu_4$ families; uniform random spans of dimension $3,4,5$), every one trivialised with at most $\lfloor\log_2\dim V\rfloor$ Hadamards. The strong form $h_0(V)\le\lfloor\log_2\dim V\rfloor$ would give $a_{\max}\le2\log_2\dim V$ and is false if route 03's Theorem 3.2 holds ($M=14$, $a_{\max}=8$). Natural test: two-strand chains at $L=2,3$ (does a Clifford with $L+1$ base-qubit Hadamards trivialise them?).

## Evidence

`attacks/round29-depth/04-depth-vs-qubits.md` Computation 3.4, Conjecture 3.5.

## History

- 2026-10-10 created in round 29 by route 04.
- 2026-10-10 checked by round 29 route 14 (`attacks/round29-depth/14-referee-04.md`): well posed, not refuted by anything known (two-strand chains need $h_0\ge L+1<n$); evidence confirmed exactly for $V_4$ and $R_3$ ($h_0=2$). Conjecture, so status unchanged.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
