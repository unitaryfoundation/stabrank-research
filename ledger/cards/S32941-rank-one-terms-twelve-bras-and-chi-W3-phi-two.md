---
id: S32941
aliases: [S32941]
kind: proposition
title: refined bra count - 12 n_1 + 5 n_2 <= 56 (|T| - chi(phi)) for Z_L-odd decompositions of W_3 (x) phi; product decompositions need 14/11 chi(phi) terms; chi(W_3 (x) phi) = 2 iff chi(phi) = 1
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0316, S32800, S32803]
related: [S0367, S0317, S0321]
proofs: [attacks/round52-first-rungs/06-referee-01.md]
referees: []
superseded_by:
tags: [W-state, lower-bound, structure, entangled-terms]
lean:
statement_sha: f1eea504a03ca299
---

## Statement

Let $\phi\ne0$ be a vector on qubits $R$, and let $T$ be a decomposition of $W_3\otimes\phi$ into stabilizer states $s$ with $Z_Ls=-s$. Let $n_1$ and $n_2$ be the numbers of $s\in T$ whose reduced state on the three $W_3$ qubits has rank $1$ and rank $2$. Then (1) $12\,n_1+5\,n_2\le56\,(|T|-\chi(\phi))$. In particular, if every term is a product across the cut, then $|T|\ge\frac{14}{11}\chi(\phi)$, and every product decomposition of $\psi_{3,b}$ over $\mathcal D(3,b)$ has at least $\frac{14}{11}\lceil b/2\rceil$ terms. (2) $\chi(W_3\otimes\phi)=2$ if and only if $\chi(\phi)=1$.

## Description

A sharpening of the double count in [[S32800]], found while refereeing it.

(1) A rank-1 term has $L$-range $\mathbb C\lambda$ with $\lambda$ a stabilizer state of the odd space $\mathcal O$. In the two-qubit compressed picture, $15$ stabilizer states are orthogonal to $\lambda$. At most $3$ of them are also orthogonal to $W_3$: the four $W_3$-orthogonal stabilizer states span $\mathcal O\cap W_3^\perp$, and $W_3$ is not a stabilizer state. So at least $12$ of the $56$ bras of [[S32800]] kill the term, against $5$ for rank $2$.

The product-class slope $\frac7{11}$ improves $\frac{27}{25}\cdot\frac12$ (REPORT remark), $\frac{56}{51}\cdot\frac12$ ([[S32800]]) and the unadopted round-42 bound $\frac54\cdot\frac12$. The bound is tight at $\psi_{3,3}$ ($\lceil28/11\rceil=3$).

(2) Take an optimal decomposition with $|T|=2$; it is $Z_L$-odd by [[S0316]]. [[S32800]] forces $\chi(\phi)\le2$, and if $\chi(\phi)=2$ it forces both terms to have Schmidt rank $4$, which [[S32803]] excludes. So $W_3\otimes\phi$ needs at least $\chi(\phi)+1$ terms when $\chi(\phi)=2$. For $\phi=W_b$ this is already in [[S0317]].

## Evidence

`attacks/round52-first-rungs/06-referee-01.md`, Section 3.2; hand checks in its Section 2 (the block decompositions of $\psi_{3,3}$ and $\psi_{3,6}$, and the pairing decomposition).

## History

- 2026-11-21 created in round 52 by referee line 06 (observation while refereeing line 01); unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
