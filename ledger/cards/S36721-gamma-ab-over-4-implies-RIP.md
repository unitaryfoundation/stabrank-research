---
id: S36721
aliases: [S36721]
kind: theorem
title: reduction - gamma(a,b) >= ab/4 for all a, b (S0339) implies the robust padding statement S36515 with C = 4, through the trivial decomposition into ab computational basis states
status: proved
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0004, S36514]
assumes: [S0339]
concludes: [S36720]
related: [S0338, S36720, S36513]
proofs: [attacks/round55-beyond-linear/08-referee-02.md]
referees: []
superseded_by:
tags: [reduction, restriction, padding, second-layer, W-state]
lean:
statement_sha: b6f84ea633afcf87
---

## Statement

If $\gamma(a,b)=\chi(W_a\otimes W_b)\ge ab/4$ for all $a,b\ge1$ ([[S0339]]), then the statement of [[S36515]] holds with $C=4$; moreover the decomposition $T^\flat$ it asks for can be taken to be $T_0=\{e_i\otimes e_j:i\in B_1,\ j\in B_2\}$ (all coefficients $1$) for every input $T$, and the conclusion then holds with probability $1$ and for every order of the rewriting of [[S36514]](c).

## Description

Proof. $W_a\otimes W_b=\sum_{i\in B_1,j\in B_2}e_i\otimes e_j$, so $T_0$ is a decomposition with $ab\le4\gamma(a,b)\le4|T|$ terms. Its hyperplane pairs are pairs of distinct basis states $e_x,e_y$, which are the halves of $s=e_x+e_y$ on the flat $A=\{x,y\}$; so $T_0$ is split-reduced. For every $R$ the merged restriction of $T_0$ to $x_R=0$ is the set of basis states $e_i\otimes e_j$ with $i,j\notin R$ (distinct, so no merges), it is split-reduced, so every split reduction leaves it unchanged, and all its terms have support dimension $0<4\le4\log_2(2|T|)$. Hence no restricted term of dimension $\ge4\log_2(2|T|)$ exists at all. The same argument gives: if $\gamma(a,b)\ge ab/C_0$ on a set of cells, the statement of S36515 holds on those cells with $C=\max(C_0,1)$; in particular [[S0338]] ($\gamma(m,m)=\Omega(m^2)$) implies S36515 on the diagonal $a=b$.

Meaning: S36515 is not independent of bounds on $\gamma$, as its own Description claims; it follows from the open quadratic conjectures, and its negation would refute S0339 (and, on the diagonal, S0338). It also does not express the padding notion intended by round 55 line 02, because the padded decomposition need not be related to $T$. The termwise version [[S36720]] closes this loophole.

## Evidence

`attacks/round55-beyond-linear/08-referee-02.md`, Section 1.7, Problem 1.

## History

- 2026-11-22 created in round 55 by the referee of line 02 (file 08).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
