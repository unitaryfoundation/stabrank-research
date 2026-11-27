---
id: S4468
aliases: [S4468]
kind: proposition
title: Three independent real phases have peak at most 7, and 7 is attained
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4460, S4464]
assumes: []
concludes: []
related: [S2385, S4467]
proofs: [attacks/round39-fullsupport/L02-note.md]
referees: [attacks/round39-fullsupport/referee-T04.md]
superseded_by:
tags: [peak, small-cases, warning, round39]
lean:
statement_sha: ee836a324d20b37c
---

## Statement

For linearly independent real quadratic phases $\phi_1,\phi_2,\phi_3$ on $\mathbb F_2^n$ and every $x_0$, $K_{\mathrm{span}(\phi_j)}(x_0)\le7$. Equality holds for $\{1,p_1,p_2\}$ with $p_1,p_2$ on disjoint two-bit blocks, each equal to $1$ at one point of its block and $-1$ at the other three, at the point where both are $1$.

## Description

With $p_0,\dots,p_3$ the four class densities of $(a,b)$, $K=1/(p_0+h)$, $h=(\sum_{i\ge1}1/p_i)^{-1}$. Warning gives $p_0\ge\frac1{16}$ and each level set of $a,b,ab$ through $x_0$ has density at least $\frac14$. Concavity of $h$ reduces to one variable, where $t+h(t)$ increases from $\frac17$. Together with S4460(g), the sharp peak values for $s=1,2,3$ are $1,4,7$, not $s^2$ at $s=3$. They equal $\max_{|\Delta|=s}\#\{(A,B)\in\Delta^2:A\cup B\in\Delta\}$ of S4464.

## Evidence

`attacks/round39-fullsupport/L02-note.md`, Section 9.

## History

- 2026-10-31 created in round 39 by agent L02.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T04.md`): Correct. $K=1/(p_0+h)$ rederived; Warning and $RM(2,n)$ constraints valid; vertex, derivative and $\frac1{16}+\frac9{112}=\frac17$ recomputed; equality at densities $(1,3,3,9)/16$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
