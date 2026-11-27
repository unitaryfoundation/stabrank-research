---
id: S4570
aliases: [S4570]
kind: proposition
title: A constant-weight quadratic map has weight divisible by 2^(ceil(h/2)-1) and at least (2/3)(1-2^-h)2^ceil(h/2) coordinates, with no independence hypothesis
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S0039]
assumes: []
concludes: []
related: [S4532, S4497, S4524]
proofs: [attacks/round40-conditioning/M04-note.md]
referees: [attacks/round40-conditioning/referee-U08.md]
superseded_by:
tags: [round40, gadget, constant-weight, divisibility, delta-0]
lean:
statement_sha: a0316ebac9a95aa6
---

## Statement

An $(h,m,k)$ map is $F=(f_1,\dots,f_m):\mathbb F_2^h\to\mathbb F_2^m$ with quadratic coordinates, $F(0)=0$, and $|F(x)|=k\ge1$ for all $x\ne0$. Then $\sum_j(-1)^{f_j}=(m-2k)+2k\delta_0$, $2^{\lceil h/2\rceil-1}$ divides $k$, and $m\ge\frac43(1-2^{-h})k\ge\frac23(1-2^{-h})2^{\lceil h/2\rceil}$. More generally, if $\sum_jn_j(-1)^{f_j}=N\delta_0$ with integers $n_j$ of gcd 1, $N\ne0$, and quadratic $f_j$ with $f_j(0)=0$, then $2^{\lceil h/2\rceil}$ divides $N$, and $\sum_j|n_j|\ge2^{\lceil h/2\rceil}$.

## Description

Lemma 2.3 of `attacks/round23-capture/53-compute-E.md` proved this for even $h$ under pm-independence. Weight divisibility of quadratics does it in two lines, with no hypothesis: sum $|F(x)|$ over $x$; $2^h-1$ is odd; a nonzero quadratic with $f(0)=0$ has weight at most $\frac342^h$. The second form says a real decomposition with $|n_j|\le B$ has at least $2^{\lceil h/2\rceil}/B$ terms. Tight at $(2,1,1)$, $(4,3,2)$, $(5,6,4)$, $(6,6,4)$.

## Evidence

`attacks/round40-conditioning/M04-note.md`, Proposition 1.1.

## History

- 2026-10-31 created in round 40 by agent M04.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U08.md`): Correct. Dickson weights, oddness of $2^h-1$, the bound $\mathrm{wt}(f)\le\frac342^h$ and $(2^h-1)N=2\sum_jn_j\mathrm{wt}(f_j)$ give every clause. Instances at $h=1,\dots,6$ recomputed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
