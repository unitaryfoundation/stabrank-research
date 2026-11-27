---
id: S33926
aliases: [S33926]
kind: question
title: NC3 - are there no two-qubit Cliffords G_1, G_2, G_3 and a, b != 0 with M_3 - a M_1 - b M_2 = h f^T (M_j(x,y) = <y|G_j|x>, h the indicator of the nonzero vectors, 0 != f with f(00) = 0)? A yes gives tau_3(3) = 6
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34071]
related: [S33928, S33929, S33624]
proofs: []
referees: []
superseded_by:
tags: [W-state, pencil, question, exact-values]
lean:
statement_sha: c5db2b0a9dfa89ca
---

## Statement

Let $h=\mathbf 1_{\mathbb F_2^2\setminus\{0\}}\in\mathbb C^4$. Is it true that there are no two-qubit Clifford unitaries $G_1,G_2,G_3$, no scalars $\alpha,\beta$ with $\alpha\beta\ne0$, and no nonzero $f\in\mathbb C^4$ with $f(00)=0$ such that the $4\times4$ matrices $M_j(x,y)=\langle y|G_j|x\rangle$ satisfy $M_3-\alpha M_1-\beta M_2=h\,f^T$?

## Description

By [[S33923]] a five-term family for the $\tau_3(3)$ pencil contains three such Cliffords, so a yes gives $\tau_3(3)=6$ ([[S33928]]). It is a finite statement about the $11520$ two-qubit Cliffords modulo phases, so a small computation can settle it. Round 52 runs under a no-numerics rule and does not do it. Hand checks: $G_1=\mathbb 1$, $G_2$ a translation and $\alpha=\pm\beta$ fail (equal rows, or row norms force $f=0$). Conditions to use: the relation forces row $00$ and column $00$ of $M_3-\alpha M_1-\beta M_2$ to vanish and its three other rows to be equal; on the 3-dimensional space $\{u:f^Tu=0\}$, $M_1^{-1}M_3=\alpha\mathbb 1+\beta M_1^{-1}M_2$. A no would give a five-term family only if the fourth and fifth terms also fit, so a no does not by itself give $\tau_3(3)=5$.

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Section 2 (NC3) and Proposition 43.5.

## History

- 2026-11-22 created in round 52 by line 43.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
