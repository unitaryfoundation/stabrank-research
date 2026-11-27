---
id: S32980
aliases: [S32980]
kind: proposition
title: block schemes with point junk, corrected - chi(psi_{3,c} + J) <= t with J on j strings gives gamma(3,cl) <= lt + j ceil(l/2) and lambda(3) <= (t + j/2)/c; only t >= gamma(3,c) - chi(J) holds
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0350]
related: [S32895, S32897, S32982, S0319, S0366]
proofs: [attacks/round52-first-rungs/08-referee-04.md]
referees: []
superseded_by:
tags: [W-state, upper-bound]
lean:
statement_sha: 6802ef957222282d
---

## Statement

Let $c\ge1$, let $J$ be a vector on $3+c$ qubits supported on $j$ strings, and suppose $\chi(\psi_{3,c}+J)\le t$. Then $\gamma(3,cl)\le lt+j\lceil l/2\rceil$ for all $l\ge1$, hence $\lambda(3)\le(t+\frac j2)/c$; if the nonzero coefficients of $J$ have pairwise ratios in $\{\pm1,\pm i\}$, also $\gamma(3,cl)\le lt+\lceil lj/2\rceil$. Moreover $t\ge\gamma(3,c)-\chi(J)\ge\gamma(3,c)-j$. In particular, if some optimal decomposition of $\psi_{3,c}$ has $p\ge1$ terms that are basis states, then $\lambda(3)\le(\gamma(3,c)-\frac p2)/c$, and the coefficients of any two of those terms have ratio outside $\{\pm1,\pm i\}$.

## Description

Replaces [[S32895]]. That card's proof used "two basis states span a two-point stabilizer state" to bound junk on $N$ strings by $\lceil N/2\rceil$. That is false for unequal coefficients: $|x\rangle+2|y\rangle$ has rank $2$. So its finite bound $lt+\lceil lj/2\rceil$ and its lower bound $t\ge\gamma(3,c)-\lceil j/2\rceil$ fail in general. The slope $(t+\frac j2)/c$ survives: pair copy $m$ with copy $m+1$ string by string, where equal coefficients give two-point stabilizer states. Every instance with $j\le1$ is unaffected: the block decomposition $(3,2,1)$ and the target $(6,4,1)$ of [[S32897]].

The wrong lower bound had excluded live candidates. An optimal decomposition of $\psi_{3,c}$ with two basis-state terms has $(c,t,j)=(c,\gamma(3,c)-2,2)$. For $c=4,5,6$ this gives $\lambda(3)\le\frac34,\frac45,\frac23$ ([[S32982]]). Optimality forces the two coefficients to have a ratio outside $\{\pm1,\pm i\}$, since otherwise the two terms merge.

## Evidence

`attacks/round52-first-rungs/08-referee-04.md`, Section 1.6 (the error in line 04's Proposition 10) and Section 2, Proposition R2 (proof).

## History

- 2026-11-21 created in round 52 by referee line 08, correcting [[S32895]] (line 04, Proposition 10).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
