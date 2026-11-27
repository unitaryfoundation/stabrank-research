---
id: S33928
aliases: [S33928]
kind: theorem
title: reduction - NC3 (no Clifford triple with M_3 - a M_1 - b M_2 = h f^T) implies tau_3(3) = 6
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34071]
assumes: [S33926]
concludes: [S33929]
related: [S33623, S33624]
proofs: [attacks/round52-first-rungs/43-pencil-tau.md]
referees: [attacks/round52-first-rungs/48-referee-43.md]
superseded_by:
tags: [W-state, pencil, reduction, exact-values]
lean:
statement_sha: 95925f5eca6f81ff
---

## Statement

If [[S33926]] holds, then $\tau_3(3)=6$.

## Description

$5\le\tau_3(3)\le6$ by [[S33623]] and the referee sharpening $\tau_3(\ell)\ge\ell+2$. If $\tau_3(3)=5$, [[S33923]] gives four terms of full $P'$-support over distinct points of $\mathbb P(V/U)$. Take three of them. The first two lie over independent points, the third over $\alpha\pi(s_1)+\beta\pi(s_2)$ with $\alpha\beta\ne0$, so $s_3-\alpha s_1-\beta s_2\in U=h\otimes\mathbb C[N]$, and the difference is nonzero by independence. Each $s_j$ is $(\mathbb 1\otimes C_j)|\Phi\rangle$, i.e. a matrix $\langle y|G_j|x\rangle$ with $G_j$ a two-qubit Clifford up to transposition conventions. This contradicts [[S33926]]. With $\tau_3(3)=6$ the conjecture $\tau_3(\ell)=2\ell$ of [[S33624]] would hold for $\ell\le3$.

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Proposition 43.5 and Section 2.

## History

- 2026-11-22 created in round 52 by line 43.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/48-referee-43.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
