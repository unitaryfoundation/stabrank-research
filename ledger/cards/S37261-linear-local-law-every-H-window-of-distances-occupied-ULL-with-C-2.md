---
id: S37261
aliases: [S37261]
kind: theorem
title: linear local law - in a zero-sum free decomposition of a vector vanishing where a block has weight at least 2, at every term u every window (tau, tau+H_K] of Lagrangian distances is occupied while the sum of delta+1 over the ball of radius tau is at most pi_u - 2; hence ULL with C=2, A=2
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37300, S37022, S36780, S36660, S37260]
assumes: []
concludes: []
related: [S37024, S37020, S37140, S37262, S37302, S1125]
proofs: [attacks/round56-milestone/01-ull-window.md]
referees: [attacks/round56-milestone/08-referee-01a.md, attacks/round56-milestone/09-referee-01b.md]
superseded_by:
tags: [W-state, product, Lagrangian-distance, ball-growth, frame, uncertainty-principle, NORM-BASED, second-layer]
lean:
statement_sha: 944f065d1b300cab
---

## Statement

Let $B$ be a coordinate set, $\phi:\mathbb F_2^n\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with all $c_v\ne0$ and no nonempty $N\subseteq T$ with $\sum_{v\in N}c_vv=0$. Let $\delta$ be the Lagrangian distance of S36780, $\pi_u=\dim\pi_B(V_u)$, and $H_K=\lfloor\Lambda(K)+\log_2K\rfloor+1$ with $\Lambda$ of S36660.
(a) For every $u\in T$ and every integer $\tau\ge0$ with $\sum_{v\in T,\ \delta(u,v)\le\tau}(\delta(u,v)+1)\le\pi_u-2$, some $v\in T$ has $\tau<\delta(u,v)\le\tau+H_K$.
(b) For every $u\in T$ and real $r\ge2\Lambda(K)$ with $\pi_u\ge2r\,|\{v\in T:\delta(u,v)\le2r\}|$, some $v\in T$ has $r\le\delta(u,v)\le2r$; that is, the statement of S37024 holds with $C=2$, $A=2$.

## Description

(a) Take an information set $B'\subseteq B$ of $\pi_B(V_u)$ and the Clifford $g$ of S37300 that makes $u$ full-dimensional while preserving $\delta$, $\pi_{B'}$, vanishing on $Y_{B'}$ and zero-sum freeness. In $gT$ every term meets $A_{gu}=\mathbb F_2^n$ and $e=0$, so S36780(c) gives $\delta\le\sigma\le\delta+1$. An empty window $(\tau,\tau+H_K]$ makes $\tau+1$ a gap level of Lemma L (S37022) at $gu$ whose aligned set is the ball $\{\delta\le\tau\}$, and the hypothesis is its budget; Lemma L(a) then says the ball is a zero-sum on $A_{gu}$, i.e. everywhere: contradiction. At a top term the same conclusion with $\delta$ replaced by the level $\ell\in[\delta/2,\delta]$ follows from S37260 without the frame change. (b): $\tau=\lceil r\rceil-1$; the budget is $\le\lceil r\rceil|B(u,2r)|\le\pi_u-2$, and $H_K\le2\Lambda(K)\le r$ puts the window inside $[r,2r]$. Compared with S37020(a) (ratio 6 plus the deficit) and S37302 (line 02: ULL with $C=7$ via S37020(a) in the frame of S37300): the gap is additive, so balls grow linearly within budget, not geometrically. With S37025 at $C=2$ this alone gives S1125 for $\epsilon<\beta/(2+3\beta)$, $\beta=1/\log_214$ ($\approx0.094$); S37262-S37263 give $\frac17$ directly.

## Evidence

`attacks/round56-milestone/01-ull-window.md`, Section 1.3 (Theorem D, two proofs) and Section 1.1 (independent check of S37300).

## History

- 2026-11-23 created in round 56 by line 01.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/08-referee-01a.md, attacks/round56-milestone/09-referee-01b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
