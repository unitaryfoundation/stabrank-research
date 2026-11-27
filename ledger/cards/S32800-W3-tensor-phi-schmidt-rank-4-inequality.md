---
id: S32800
aliases: [S32800]
kind: theorem
title: only Schmidt-rank-4 terms escape L-bras - 51 |T| >= 56 chi(phi) - 5 t_4 for decompositions of W_3 (x) phi by Z_L-odd stabilizer states
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0301, S0316, S0326, S0373]
related: [S0367, S0368, S0363, S0350]
proofs: [attacks/round52-first-rungs/01-lambda3-entangled.md]
referees: [attacks/round52-first-rungs/06-referee-01.md]
superseded_by:
tags: [W-state, lower-bound, structure, entangled-terms]
lean:
statement_sha: 0269e6d12cf8dd44
---

## Statement

Let $\phi\ne0$ be a vector on $m\ge1$ qubits $R$, let $L$ be three further qubits with $Z_L=Z_1Z_2Z_3$, and let $T$ be a decomposition of $W_3\otimes\phi$ into stabilizer states $s$ with $Z_Ls=-s$. Let $t_4$ be the number of $s\in T$ whose reduced density matrix on $L$ has rank $4$. Then $51\,|T|\ge56\,\chi(\phi)-5\,t_4$. In particular every decomposition $T$ of $\psi_{3,b}=W_3\otimes W_b$ over $\mathcal D(3,b)$ satisfies $51|T|\ge56\lceil b/2\rceil-5t_4$.

## Description

Section 1.3 of the route file. The reduced state of a term on $L$ is a multiple of the projector onto a stabilizer code inside the $4$-dimensional space $\mathcal O$ of odd strings (dimension $1$, $2$ or $4$). Contracting $L$ with any of the $56$ stabilizer bras $\beta\in\mathcal O$ with $\langle\beta|W_3\rangle\ne0$ maps the target to a multiple of $\phi$, so it annihilates at most $|T|-\chi(\phi)$ terms. A term whose $L$-range is a proper code is annihilated by at least $5$ of the $56$ bras: the complementary $2$-dimensional code holds $6$ stabilizer states and at most one is orthogonal to $W_3$, because $W_3$ has no Pauli symmetry beyond $Z_L$. Double counting gives $5(|T|-t_4)\le56(|T|-\chi(\phi))$. Optimality is not used; every optimal decomposition of $W_3\otimes\phi$ is $Z_L$-odd by [[S0316]].

Consequences (route file Section 1.4): the theorem implies [[S0367]] (with $t_4\le|T_E|$ and $t_4\le|T|$); decompositions with $t_4=0$, in particular those with $T_E=\emptyset$, have $|T|\ge\frac{56}{51}\lceil b/2\rceil$; a positive answer to [[S0368]] gives $\lambda(3)\ge\frac12+\frac{5\varepsilon}{56}$ (better than $\frac{2\varepsilon}{49}$), and the hypothesis can be weakened to "at least $\kappa b$ terms of Schmidt rank at most $2$ in infinitely many optimal decompositions"; if $\lambda(3)=\frac12$ then every optimal decomposition of $\psi_{3,b}$ has all but $o(b)$ terms of Schmidt rank $4$. The constant $\frac5{56}$ cannot exceed $\frac1{10}$ by any weighting of the bras. The $a=3$ case of line 02's Theorem 3 (card S32830, $26|T|\ge27\lceil b/2\rceil-|T_{\max}|$ with $T_{\max}=T_4$) follows from this theorem; route file Section 1.8. Terms of Schmidt rank $4$ are charged by [[S32802]].

## Evidence

`attacks/round52-first-rungs/01-lambda3-entangled.md`, Lemmas 1 and 2, Theorem A, Corollaries A1 to A4. Hand checks: the block decomposition of $\psi_{3,3}$ ($t_4=0$, $153\ge112$).

## History

- 2026-11-21 created in round 52 by line 01.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
