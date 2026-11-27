---
id: S32803
aliases: [S32803]
kind: lemma
title: two stabilizer states of Schmidt rank 4 across L | R never combine to W_3 (x) phi with phi nonzero
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S32801]
related: [S32800, S32807, S0321]
proofs: [attacks/round52-first-rungs/01-lambda3-entangled.md]
referees: [attacks/round52-first-rungs/06-referee-01.md]
superseded_by:
tags: [W-state, structure, entangled-terms]
lean:
statement_sha: b0fe4901c1bcdc9e
---

## Statement

Let $s_1,s_2$ be stabilizer states on $L\cup R$, $L=\{1,2,3\}$, with $Z_Ls_i=-s_i$ and reduced states of rank $4$ on $L$, and let $c_1,c_2\ne0$. If $c_1s_1+c_2s_2=W_3\otimes\phi$, then $\phi=0$.

## Description

Lemma 4 of the route file. Writing $s_i=\frac12\sum_{x}|x\rangle\otimes J_i|x\rangle$ with $J_i$ an isometry of the odd space $\mathcal O$ onto a $4$-dimensional code, the hypothesis says $c_1J_1+c_2J_2$ vanishes on the $3$-dimensional complement of $W_3$ in $\mathcal O$. That forces equal codes and makes $J_2^\dagger J_1$ a two-qubit Clifford unitary acting as a scalar on $W_3^\perp$; a trace computation with $Z_2$ ($\langle W_3|Z_2|W_3\rangle/3=\frac13$) shows no non-scalar Clifford does that. The only collapse statement for Schmidt-rank-4 terms in hand; the open problem [[S32807]] asks for $\Theta(b)$ of them. With [[S0321]] it gives: a decomposition of $\psi_{3,3}$ by Schmidt-rank-4 terms has at least $4$ terms.

## Evidence

`attacks/round52-first-rungs/01-lambda3-entangled.md`, Section 1.5, Lemma 4.

## History

- 2026-11-21 created in round 52 by line 01.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
