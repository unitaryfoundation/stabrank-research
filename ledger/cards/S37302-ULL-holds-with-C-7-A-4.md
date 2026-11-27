---
id: S37302
aliases: [S37302]
kind: theorem
title: ULL holds with C = 7 and A = 4 - in every zero-sum free decomposition of a vector vanishing where the block has weight at least 2, every term u has a term at Lagrangian distance in [r,7r] for every real r at least 4 Lambda(K) with pi_u at least 7r |B(u,7r)|
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37301, S36780, S36660]
assumes: []
concludes: []
related: [S37024, S37025, S37140, S37020, S37023, S37303, S1125]
proofs: [attacks/round56-milestone/02-ull-adversary.md]
referees: [attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md]
superseded_by:
tags: [W-state, product, Lagrangian-distance, ball-growth, structure, frame, NORM-BASED, second-layer]
lean:
statement_sha: 14cd7caa0abf39bb
---

## Statement

Let $B$ be a coordinate set, $\phi:\mathbb F_2^N\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with all $c_v\ne0$ and no nonempty $N_0\subseteq T$ with $\sum_{v\in N_0}c_vv=0$. Let $\delta$ be as in S36780, $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$, $\pi_u=\dim\pi_B(A_u)$, and $\Lambda$ as in S36660. If $u\in T$ and the real $r\ge4\Lambda(K)$ satisfy $\pi_u\ge7r\,|B(u,7r)|$, then some $v\in T$ has $r\le\delta(u,v)\le7r$.

## Description

This is the statement of the conjecture ULL (S37024) with $C=7$, $A=4$, so it proves S37024 (which is monotone in $C$). Proof: suppose the annulus $[r,7r]$ is empty; let $\rho$ be the largest distance below $r$ (an integer, $\rho<r$), so $B(u,\rho)=\{w:\delta(u,w)<r\}$ and $n=|B(u,\rho)|\le|B(u,7r)|$; the budget $\rho+(n-1)(2\rho+1)+2\le7rn\le\pi_u$ holds; the deficit-free closure S37301 gives $v$ with $\rho<\delta(u,v)\le6\rho+2H_n+1<7r$, using $2H_n+1\le2\Lambda(K)+2\log_2K+3\le4\Lambda(K)\le r$ (as $\Lambda(K)\ge8+\log_2K$); and $\delta(u,v)>\rho$ forces $\delta(u,v)\ge r$. Before this card ULL was proved only for $r\ge\Delta_u+2H_K+1$ (S37020(a)); the open window below the deficit is closed by the frame change S37300. With S37025 this gives the milestone S1125 (card S37303), and with S37023 polynomial ball growth at every term (S37304). NORM-BASED through S37020.

## Evidence

`attacks/round56-milestone/02-ull-adversary.md`, Section 1.3 (Theorem U).

## History

- 2026-11-23 created in round 56 by line 02.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
