---
id: S4485
aliases: [S4485]
kind: proposition
title: Q(1) = Q(2) = 2, Q(3) = Q(4) = 4, fs(D^4_1) = 4; additive recursions for fs of layers fail at (4,0) and, with k-1, at (2,1), (4,1)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0004, S4481]
assumes: []
concludes: []
related: [S2385, S4484]
proofs: [attacks/round39-fullsupport/L04-note.md]
referees: [attacks/round39-fullsupport/referee-T08.md]
superseded_by:
tags: [full-support, exact, small-cases, additive-recursion, round39]
lean:
statement_sha: 72b97a4e1a7b3ad3
---

## Statement

Let $Q(m)$ be the full-support rank of $|0^m\rangle$. Then $Q(1)=Q(2)=2$, $Q(3)=Q(4)=4$, and $\mathrm{fs}(D^4_1)=4$. Hence no inequality $\mathrm{fs}(D^n_k)\ge\mathrm{fs}(D^{n-1}_k)+g$ with $g\ge1$ holds at $(n,k)=(4,0)$, and no inequality $\mathrm{fs}(D^n_k)\ge\mathrm{fs}(D^{n-1}_{k-1})+g$ with $g\ge1$ holds at $(n,k)=(2,1)$ or $(4,1)$.

## Description

Proof of $Q(3)\ge4$. Normalise $\delta_0=\alpha+\beta\rho_2+\gamma\rho_3$ with phases $\rho_j(0)=1$, $\alpha+\beta+\gamma=1$. If a phase is constant $\kappa$ on the nonzero points of a plane $P$ through 0, then $\kappa=\pm1$, and if $\kappa=-1$ it takes two opposite values on a coset of $P$ (its restriction is $(-1)$ to a degree 2 polynomial of odd weight). With three nonzero terms, two circles show that $(\rho_2,\rho_3)$ takes at most two values on nonzero points, and $(1,1)$ is not one of them. The Fano plane is not 2-colourable, so some $P\setminus0$ has one colour $(u,v)\in\{\pm1\}^2$. Changing the reference term, $(u,v)=(-1,-1)$. On a coset of $P$ both $\rho_2,\rho_3$ take two opposite values, which forces the second colour to be $(1,1)$, a contradiction. Fewer terms are excluded in the same way.

$\mathrm{fs}(D^4_1)\ge Q(3)$ by pinning $x_4=1$, and $\le4$ by [[S4481]](3).

By S4484(3), a positive gain with $k-1$ at $(2m,1)$ would be a new decomposition of $\delta_0$ on $2m-1$ variables.

## Evidence

`attacks/round39-fullsupport/L04-note.md`, Section 5.

## History

- 2026-10-31 created in round 39 by agent L04.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T08.md`): Correct. Fano colouring proof of $Q(3)\ge4$ rechecked step by step, including the reference change and the odd-weight fact; the three failed recursions follow from the values $Q(1..4)$, $\mathrm{fs}(D^2_1)=2$, $\mathrm{fs}(D^4_1)
- 2026-10-31 $Q(n)$ here is $E(n)$ of S0039. These values were already there. The next values are not the tower: $E(6)\le7$ by S4532.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
