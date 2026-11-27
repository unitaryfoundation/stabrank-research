---
id: S33534
aliases: [S33534]
kind: lemma
title: at excess K the squared overlaps of a term with its non-orthogonal partners sharing a signed Pauli sum to at most 2K; sharp in order by splitting a |0> factor
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33065, S33530]
assumes: []
concludes: []
related: [S33313, S33531, S33532, S33537]
proofs: [attacks/round52-first-rungs/30-adaptive-w-stability.md]
referees: [attacks/round52-first-rungs/35-referee-30.md]
superseded_by:
tags: [W-state, structure, gram, NORM-BASED]
lean:
statement_sha: 2e167fc054131382
---

## Statement

Let $m\ge2$ and $S$ a set of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$ and $K=|S|-\lceil m/2\rceil$; let $L_t$, $A_t$, $d_t$ be Lagrangian, support and support dimension, and $\hat t$ the normalized states. For $t\in S$, let $N_t$ be the set of $t'\in S\setminus\{t\}$ with $\langle t,t'\rangle\ne0$ whose Lagrangian meets $L_t$ in an element with nonzero $X$-part. Then $\sum_{t'\in N_t}|\langle\hat t,\hat t'\rangle|^2\le2K(1-2^{-d_t})$. Moreover, for every $m\ge6$ there is such an $S$ with $K=1$ containing two states $t_1,t_2$ with $t_2\in N_{t_1}$, $|\langle\hat t_1,\hat t_2\rangle|^2=\frac12$ and support dimensions $5$ and $4$.

## Description

Lemma 6 and Example 7 of the route file. Proof: each signed Pauli with nonzero $X$-part is shared by at most $K+1$ terms ([[S33065]](i)); a non-orthogonal partner has the same signs on all of $L_t\cap L_{t'}$ and $|\langle\hat t,\hat t'\rangle|^2=|L_t\cap L_{t'}|/2^m$; double count. At $K=0$, $N_t=\emptyset$ ([[S33530]]). Example: optimal decompositions may contain $t=|0\rangle_i\otimes u$ (allowed by [[S33313]](ii)); replace it by $(|0\rangle+|1\rangle)\otimes u$ and $|1\rangle\otimes u$. With a dimension-$4$ term of the $5$-gadget decomposition of $W_6$ ($\frac12\mathbf 1_{O_5}\otimes|0\rangle_6$), extended to $W_m$ by pairings on the other $m-6$ qubits, this gives dimensions $5$ and $4$; it gives dimension $d+1,d$ whenever an optimal decomposition has a dimension-$d$ term with a $|0\rangle$ factor. So the Gram conditioning of [[S33532]] is an excess-$0$ phenomenon, while the $\ell^2$ norm of the coefficients stays bounded; hence the open statement [[S33537]] is phrased with $\|\hat c\|_2$.

## Evidence

`attacks/round52-first-rungs/30-adaptive-w-stability.md`, Section 1.6.

## History

- 2026-11-22 created in round 52 (wave 3) by line 30.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/35-referee-30.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
