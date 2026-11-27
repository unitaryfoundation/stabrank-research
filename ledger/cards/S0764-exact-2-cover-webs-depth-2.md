---
id: S0764
aliases: [S0764]
kind: lemma
title: exact 2-cover webs of real pieces - half their signed sum is a 0/+-1 vector of presented depth 2 supported on agreement sets
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0763]
related: [S0110, S0184, S0442, S0443, S0159]
proofs: [attacks/round29-depth/08-layer-followups.md]
referees: [attacks/round29-depth/21-referee-08.md]
superseded_by:
tags: [exact, 2-adic, exchange, geometry]
lean:
statement_sha: 510c404a9b584be0
---

## Statement

Let $s_j=(-1)^{q_j}\mathbf 1_{A_j}$, $j\in J$, be linearly independent real stabilizer states such that every point of $\bigcup_JA_j$ lies in exactly two of the flats $A_j$, and let $\epsilon_j\in\{\pm1\}$. Then $z=\frac12\sum_J\epsilon_js_j$ takes values in $\{0,\pm1\}$, with $z=\epsilon_i(-1)^{q_i}$ at the points of $A_i\cap A_j$ where $\epsilon_i(-1)^{q_i}=\epsilon_j(-1)^{q_j}$ and $z=0$ elsewhere; the presented depth of $z$ in $(s_j)_J$ is $2$, and $e^{\min}(\mathrm{span}(s_j)_J,z)=2$ whenever the span contains no stabilizer state besides multiples of the $s_j$.

## Description

Pointwise evaluation; the depth statement is [[S0763]](b) applied to the kernel element $J$, and rigidity makes $L_S=L_B$. The support of $z$ is a union, over the intersection flats $A_i\cap A_j$, of agreement sets of two quadrics (level sets of $q_i+q_j$). Cases: $\lvert J\rvert=2$, $A_1=A_2$ is the sieve pair of [[S0110]](iii); $\lvert J\rvert=3$ is the triangle of cosets of [[S0184]] and [[S0443]]; [[S0442]](5) bounds every multiplicity-2 web by depth $2$. A connected six-piece instance carries the second exponent-2 divisor of the $\chi(D^{10}_2)\le9$ witness ([[S0765]]), the first connected 2-cover with more than three pieces seen in a layer decomposition.

## Evidence

Route file section A, Lemma A.2.

## History

- 2026-10-10 created in round 29 by route 08.
- 2026-10-10 refereed by round 29 route 21 (`attacks/round29-depth/21-referee-08.md` (d)): Correct (pointwise values; unique coefficients $\epsilon_j/2$ give presented depth $2$; if the only stabilizer states of the span are the $\mu_4$-multiples of the $s_j$, every stabilizer basis has depth $2$). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
