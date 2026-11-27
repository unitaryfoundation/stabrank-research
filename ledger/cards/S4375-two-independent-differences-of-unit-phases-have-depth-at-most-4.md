---
id: S4375
aliases: [S4375]
kind: lemma
title: An integral combination of two independent differences of mu_4 functions has depth at most 4
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100]
assumes: []
concludes: []
related: [S2465, S3794, S4376]
proofs: [attacks/round38-prove/P06-note.md#s2465]
referees: [attacks/round38-prove/referee-Q12.md]
superseded_by:
tags: [round38, single-flat, depth, kernel-rank-2]
lean:
statement_sha: 6e86cda3f3f77548
---

## Statement

Let $f_1,f_2,g_1,g_2:A\to\mu_4$ be functions on a set $A$, $S_1=f_1-f_2$, $S_2=g_1-g_2$, with $S_1,S_2$ linearly independent over $\mathbb Q(i)$. If $\gamma\in\mathbb Q(i)^2$ and $\gamma_1S_1+\gamma_2S_2\in R^A$, then $\varpi^4\gamma\in R^2$.

## Description

The two-dimensional form of the size step of S3794. Every value of $S_j$ is $0$ or $\varpi^vu$ with $v\in\{1,2\}$, $u\in\mu_4$. If the depth were at least $5$, then $S_2+\kappa S_1\equiv0$ modulo $\varpi^5$ with $\kappa\in R$, up to swapping the two. Comparing valuations gives equal supports and $v(\kappa)\le1$. Then the $\mu_4$-part of $S_2/S_1$ is constant modulo $\varpi^3$, hence constant, since distinct elements of $\mu_4$ differ by valuation at most $2$. That makes $S_2$ a multiple of $S_1$.

Sharp: $1-(-1)^h$ and $(-1)^g-(-1)^{g+h}$ differ by $4gh$ for Boolean $g,h$. No Clifford structure is used. Whether three independent differences obey the same bound is not known; relations of weight 4 leave this value set, for instance $3+i=\varpi(2-i)$.

## Evidence

- `attacks/round38-prove/P06-note.md`, section S2465.

## History

- 2026-10-31 created in round 38 by agent P06.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q12.md`): Correct. Value set, supports, $v(\kappa)\le1$ and rigidity of $\mu_4$ modulo $\varpi^3$ all check. Depth at least 5 forces $S_2=\varpi^j\xi S_1$. Sharp example recomputed: $\frac14(S_1-S_2)=gh$. |
- 2026-10-31 Created in round 38: two independent differences of $\mu_4$ functions have depth at most 4; attacks/round38-prove/P06-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
