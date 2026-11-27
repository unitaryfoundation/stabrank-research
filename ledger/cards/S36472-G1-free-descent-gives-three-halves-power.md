---
id: S36472
aliases: [S36472]
kind: theorem
title: a G1-free descent is superlinear - if every optimal decomposition of W_a x W_b with m/2 <= a,b <= m is single-served at a top term, then gamma(m,m) >= m^(3/2)/24
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0320, S36471, S36372]
assumes: []
concludes: []
related: [S1125, S0338, S36171, S36473]
proofs: [attacks/round55-beyond-linear/01-unbounded-rate.md]
referees: [attacks/round55-beyond-linear/06-referee-01.md]
superseded_by:
tags: [W-state, product, Dicke, second-layer, conditional, rate]
lean:
statement_sha: 61125dc563653494
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$ (blocks $B_1,B_2$). Call a set $T$ of pairwise non-proportional stabilizer states with $\sum_{u\in T}c_uu=W_a\otimes W_b$, all $c_u\ne0$, single-served if some $t\in T$ with $\dim A_t$ maximal in $T$, the block $B$ maximizing $p=\dim\pi_B(A_t)$, and some set $I_B\subseteq B$ of $p$ coordinates affinely independent on $A_t$ satisfy: for every pair $k\ne l$ in $I_B$ some $u\in T\setminus\{t\}$ has $A_t\cap\{x_k=x_l=1\}\subseteq A_u$ and $c_tt+c_uu\equiv0$ there. If $m\ge25$ and every such $T$ with $|T|=\gamma(a,b)$ and $\lceil m/2\rceil\le a,b\le m$ is single-served, then $\gamma(m,m)\ge m^{3/2}/24$ and $\chi(D^{2m}_2)\ge m^{3/2}/24$.

## Description

Conditional (the hypothesis is a model, the negation of gap G1 at every stage). Descent from $(m,m)$ with a fresh optimal decomposition at each step: block reach (S36372) gives a top term with $p\ge m^2/(16\gamma(m,m))-\frac12$; S36471 removes $\ge(p+3)/8$ terms with two coordinates; at least $m/4$ steps occur before a block drops below $m/2$; telescoping gives $\gamma^2\ge m^3/512$. With the hypothesis at a fraction $\eta$ of the steps only, $\gamma(m,m)\ge\sqrt{\eta/512}\,m^{3/2}$. Transfer to Dicke by S0320. Not a restatement of S1125 or S0338: single-servedness is structural and is implied by no lower bound on $\gamma$.

## Evidence

`attacks/round55-beyond-linear/01-unbounded-rate.md`, Section 1.3 (Theorem 3).

## History

- 2026-11-22 created in round 55 by line 01.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/06-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
