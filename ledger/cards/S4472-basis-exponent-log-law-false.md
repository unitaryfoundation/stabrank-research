---
id: S4472
aliases: [S4472]
kind: proposition
title: The exponent of L_V/L_B for a basis of full-support phases can exceed 2 ceil(log2 M), by tensor powers of the spread family
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0100, S4471]
assumes: []
concludes: []
related: [S0424, S2107, S1485, S0420]
proofs: [attacks/round39-fullsupport/L03-note.md]
referees: [attacks/round39-fullsupport/referee-T05.md]
superseded_by:
tags: [round39, full-support, single-flat, smith-normal-form, barrier]
lean:
statement_sha: aa8c0855ec6bd75e
---

## Statement

For $k\ge1$ let $B_k$ be the $M=6^k$ products $\tau_{j_1}(x^{(1)})\cdots\tau_{j_k}(x^{(k)})$ on $(\mathbb F_2^4)^k$, with $\tau_j$ as in S4471. Then $B_k$ is independent and the exponent of $(\mathrm{span}B_k\cap R^{2^{4k}})/L_{B_k}$ is $6k$. For $k\ge3$ this exceeds $2\lceil\log_2M\rceil$; at $k=3$, $M=216$ and $18>16$.

## Description

The matrix of $B_k$ is the $k$-th Kronecker power of the matrix of S4471, and Smith exponents add over a discrete valuation ring. So the basis version of the log law is false, with constant at least $6/\log_26=2.32\ldots$ This contradicts neither S0424, whose hypothesis of full image fails here, nor S2107, which concerns $L_V/L_S(V)$. Any depth law for full-support decompositions must therefore exchange the basis, as in S1485. Whether the exponent of a basis of full-support phases is $O(\log M)$ with a larger constant stays open.

Check at $k=1$: $6\le6$. At $k=2$: $12\le12$.

## Evidence

- `attacks/round39-fullsupport/L03-note.md`, Section 2, Proposition 2.3.

## History

- 2026-10-31 created in round 39 by agent L03.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T05.md`): Correct. Kronecker power over a DVR: exponents are $k$-fold sums, largest $6k$. $\lceil\log_2216\rceil=8$ so $18>16$; $5.17k+2\le6k$ for $k\ge3$; equality $6,12$ at $k=1,2$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
