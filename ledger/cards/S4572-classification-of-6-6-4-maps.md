---
id: S4572
aliases: [S4572]
kind: theorem
title: There are exactly two (6,6,4) constant-weight quadratic maps up to GL_6(2) - the gadget of S4532 and a second one with automorphism group of order 6
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S4532, S4570, S4571]
assumes: []
concludes: []
related: [S0039, S4471]
proofs: [attacks/round40-conditioning/M04-note.md]
referees: [attacks/round40-conditioning/referee-U08.md]
superseded_by:
tags: [round40, gadget, classification, delta-0, constant-weight]
lean:
statement_sha: 99f47d97a3a3b375
---

## Statement

With the notation of S4570, every $(6,m,k)$ map with $m\le6$ has $m=6$, $k=4$, and up to $GL_6(2)$ and permutation of the coordinates there are exactly two such maps.

- Class A: the map of S4571, weights $48,48,48,36,36,36$, automorphism group of order 54.
- Class B: on $(p,q,s)\in(\mathbb F_2^2)^3$, with $N(u)=u_1+u_2+u_1u_2$, $L(u)=u_1+u_2$, $t(u,v)=N(u)+L(v)+u_1v_1+u_2v_2$, and $e(y_1,y_2,y_3)=0$ iff $y_1=y_2=y_3$: $f_1=e(p_1,q_1,s_1)$, $f_2=e(p_2,q_2,s_2)$, $f_3=N(p)+N(q)+N(s)$, $f_4=t(q,s)$, $f_5=t(s,p)$, $f_6=t(p,q)$. Weights $48,48,36,40,40,40$, automorphism group $\mathbb Z_6$.

Each gives $8\delta_0=2+\sum_j(-1)^{f_j}$. So $\delta_0$ on six bits has two inequivalent 7-term real decompositions of pattern $(2,1^6)$.

## Description

Proof. Counting weights leaves two or three functions of type $1+\mathbf 1_W$, $W$ of codimension 2 (four are excluded because a fifth function would have weight 30). On such $W$ the other five cut a line spread of $PG(3,2)$. Three such functions force a triangle $\mathbb F_2^6=A\oplus B\oplus C$, and then nonsingular bilinear maps over $\mathbb F_4$ and a count in $\mathbb Z_3$ force S4571. Two such functions: reduction of the Walsh identity mod 32 gives $\mathbf 1_{\mathcal M}=\mathbf 1_{S_4}+\mathbf 1_{S_5}+\mathbf 1_{S_6}$ for the dual bent, so the radicals are independent, and Poisson summation on $W^\perp$ fixes all signs. Class B is checked on 15 orbits. Rank distances from the doubled phase: $2,2,2,6,6,6$ for A, $2,2,4,4,4,6$ for B. Both have $\lambda_{\min}\approx0.0993$. This probably explains the inequivalent solutions of route 53, whose logs were pruned.

## Evidence

`attacks/round40-conditioning/M04-note.md`, Theorem 3.1.

## History

- 2026-10-31 created in round 40 by agent M04.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U08.md`): Correct. Steps 0-6 recounted: $a\in\{2,3\}$; triangle plus $\mathbb Z_3$ count force A; Walsh mod 32 plus Poisson force B; all 63 points of class B checked; automorphism group $\mathbb Z_6$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
