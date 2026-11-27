---
id: S37023
aliases: [S37023]
kind: lemma
title: single-annulus law forces polynomial ball growth - in a finite pseudometric space with a 1-Lipschitz budget, an occupied annulus [r,Cr] at every centre and scale gives |B(t,r_J)| at least min(2^J, pi_0/(6C r_J)) with r_J = r_0 (3C+1)^J
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: []
assumes: []
concludes: []
related: [S37020, S37024, S37025, S36781, S1125]
proofs: [attacks/round55-beyond-linear/17-polynomial-closure.md]
referees: [attacks/round55-beyond-linear/20-referee-17.md, attacks/round55-beyond-linear/23-referee-17b.md, attacks/round56-milestone/06-referee-02b.md]
superseded_by:
tags: [combinatorics, metric, ball-growth, geometric-chain, second-layer]
lean:
statement_sha: c2e8940049a61f3e
---

## Statement

Let $(T,\delta)$ be a finite pseudometric space, $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$, $\pi:T\to\mathbb R$ with $\pi(v)\ge\pi(u)-\delta(u,v)$ for all $u,v$, and $C\ge1$, $r_0\ge1$. Assume: for every $u\in T$ and every real $r\ge r_0$ with $\pi(u)\ge Cr\,|B(u,Cr)|$ there is $v\in T$ with $r\le\delta(u,v)\le Cr$. Put $\lambda=3C+1$, $r_j=r_0\lambda^j$, $\beta=1/\log_2(2\lambda)$, and let $t\in T$, $\pi_0\le\pi(t)$.
(a) For every integer $J\ge0$ with $r_J\le\pi_0/2$: $|B(t,r_J)|\ge\min\big(2^J,\pi_0/(6Cr_J)\big)$.
(b) If $r_0\le\pi_0/(12C)$, there are $\rho\ge r_0$ and an integer $s\ge0$ with $s+1>\big(\pi_0/(24C\lambda r_0)\big)^\beta$ such that $B(t,\rho)$ contains $t$ and at least $s$ further elements, and $s(\rho+1)\le\pi_0/(6C)$.

## Description

Doubling argument: at a centre $u$ the law at scale $3r_j$ either fails its budget (then the ball of radius $r_{j+1}$ is already large) or gives $v$ at distance in $[3r_j,3Cr_j]$; the balls of radius $r_j$ around $u$ and $v$ are disjoint and lie in the ball of radius $r_{j+1}$, and $v$ keeps enough budget, so the minimal ball count doubles per factor $\lambda$. Meaning for the stabilizer-rank programme: a geometric chain (Lagrangian distances growing by a fixed ratio, line 12 of round 55) cannot surround a term if the single-annulus law holds at every centre, so the obstruction to polynomial closure is local: some centre and scale where the law fails. Applied with $\delta$ the Lagrangian distance and $\pi(u)=\dim\pi_B(A_u)$ (1-Lipschitz by S36780(b)) in S37025.

## Evidence

`attacks/round55-beyond-linear/17-polynomial-closure.md`, Section 1.5 (Theorem M).

## History

- 2026-11-22 created in round 55 by line 17.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/20-referee-17.md, attacks/round55-beyond-linear/23-referee-17b.md, attacks/round56-milestone/06-referee-02b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
