---
id: S4012
aliases: [S4012]
kind: theorem
title: k-independent puncture bound and no unpunctured subflat above the exponent on singleton-pinned flats
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S4010, S4011]
assumes: []
concludes: []
related: [S3200, S2780, S2782, S3240]
proofs: [attacks/round35-repair/W2-L-note.md#s4012, attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md#thm-11]
referees: [attacks/round36-referee/referee-N71.md]
superseded_by:
tags: [round35, singleton-pinned, grassmannian-slicing, k-independent, point-indicator]
lean:
statement_sha: 2060c6969f3bf724
---

## Statement

In the setting of [[S4010]], let $T\subseteq H$, $x_0\in\Omega_T^\circ$, let $E\subseteq A_T$ be an affine flat singleton-pinned at $x_0$, and let $b\ge0$ be a cell exponent of $T$ on every affine flat $F$ with $x_0\in F\subseteq E$ (by [[S4011]], $b=b^*(|T|)$ always qualifies). Then every such $F$ satisfies
$$|F\cap\mathcal P_T|\ge2^{\dim F-b}-1,\qquad\sum_{\substack{l\in(H\setminus T)\cup L\\A_l\cap F\ne\emptyset}}2^{-\mathrm{codim}_F(A_l\cap F)}\ge2^{-b}-2^{-\dim F},$$
and no affine flat $W$ with $x_0\in W\subseteq E\setminus\mathcal P_T$ has $\dim W>b$.

## Description

Route 46 Theorem 1.1(1)-(3): the $D_k(d)$ term of S2782 disappears on singleton-pinned flats, so the working dimension depends on $b$ only. Examples of $E$: $A_T^\uparrow(x_0)$, $F_*(T)^\uparrow(x_0)$, and the route's $E_*^{(0)}(x_0)$, $Q_{\mathrm{swap}}(x_0)$, $F_{\mathrm{sun}}^{\mathrm{even}}(x_0)$. On an unpunctured $W$, $P_T^{\ne0}|_W=\delta_{x_0}$ (S3240(2) for the upward flat; same proof for any pinned $E$).

For deep cells on flats inside $F_*(T)$ take $b$ from S4018 or S4021: then $W$ has dimension at most $3$ or $2$ on a 3-cell, at most $6$, $5$ or $0$ on a 4-cell.

What was wrong with S3200. Clause 4 is false. At $k=1$, $n=5$, $T_*=1$, $T$ the cube, $E=e_1+\langle e_2+e_3,e_4+e_5\rangle$: for $d_0=1$ the Schubert sets are empty, so the Grassmannian is not covered, and both displayed sums vanish. The hitting condition is $\dim(U\cap L_l)=\dim(U\cap W_l)+1$ (S2780(1)), not $\dim(U\cap L_l)\ge c_l$, and punctures with $c_l>d_0$ can hit. Clauses 1-3 asked only $W\cap U_{\le T_*}=\emptyset$; with a high puncture they fail, so the puncture set here is $\mathcal P_T$. "Algebraic degree $\le b^*(T)$" and the forcing into $\mathrm{Ov}_{|T|+1}(H)$ are dropped; a puncture may be low.

## Evidence

- `attacks/round35-repair/W2-L-note.md`, section S4012.
- `attacks/round35-repair/referee-R19.md`, S3200.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3200.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N71.md`): Correct. Each clause is the definition of cell exponent with $|F\cap\Lambda_k|=1$, plus a union bound over $L\sqcup(H\setminus T)$; the parenthetical on $b^*(|T|)$ follows from S4011 and monotonicity. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
