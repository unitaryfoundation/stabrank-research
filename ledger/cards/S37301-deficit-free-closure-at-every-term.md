---
id: S37301
aliases: [S37301]
kind: theorem
title: deficit-free closure at every term - the adaptive law of S37020(a) holds with the deficit Delta_u replaced by 0, i.e. some term lies at Lagrangian distance in (rho, 6 rho + 2 H_n + 1] whenever the block-projection budget holds
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37300, S37020, S36780, S36820, S36660]
assumes: []
concludes: []
related: [S37024, S37140, S37302, S37304, S1125]
proofs: [attacks/round56-milestone/02-ull-adversary.md]
referees: [attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md]
superseded_by:
tags: [W-state, product, Lagrangian-distance, near-cluster, closure, frame, NORM-BASED, second-layer]
lean:
statement_sha: d5c3361f9790b708
---

## Statement

Let $B$ be a coordinate set, $\phi:\mathbb F_2^N\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with all $c_v\ne0$ and no nonempty $N_0\subseteq T$ with $\sum_{v\in N_0}c_vv=0$. With $\delta$ as in S36780, $\pi_u=\dim\pi_B(A_u)$, $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$, $\Lambda$ as in S36660 and $H_n=\lfloor\Lambda(K)+\log_2n\rfloor+1$: for every $u\in T$ and integer $\rho\ge0$, if $n=|B(u,\rho)|$ and $\pi_u\ge\rho+(n-1)(2\rho+1)+2$, then some $v\in T$ has $\rho<\delta(u,v)\le6\rho+2H_n+1$.

## Description

S37020(a) with its deficit term $\Delta_u$ removed, at every term (top or not). Proof: take $B'\subseteq B$ with $|B'|=\pi_u$ and $\pi_{B'}(V_u)=\mathbb F_2^{B'}$, and $g$ from S37300(a); by S37300(b) the data $(B',g\phi,gT)$ satisfy the hypotheses of S37020 with the same $K$, the same distances (so the same ball and $H_n$), $\dim\pi_{B'}(A_{gu})=\pi_u$, and $\Delta_{gu}=0$ because $gu$ has full support. S37020(a) at $gu$ gives the term; distances are frame-invariant. In the proof of S37020(a) the deficit enters only through $d_w-d_{u'}$ for far terms $w$ meeting a member $u'$; in the frame $g$ no term is larger than the centre. The aligned ancestors of S37140 disappear: they are larger than the centre only in the original frame. NORM-BASED through S37020 (Lemma Q S36820, S2303(2)). Gives ULL with $C=7$, $A=4$ (S37302).

## Evidence

`attacks/round56-milestone/02-ull-adversary.md`, Section 1.2 (Theorem D).

## History

- 2026-11-23 created in round 56 by line 02.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
