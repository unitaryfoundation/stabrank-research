---
id: S37024
aliases: [S37024]
kind: theorem
title: Conj ULL - in every zero-sum free decomposition of a vector vanishing where a block has weight at least 2, every term u has a term at Lagrangian distance in [r,Cr] for every r at least A Lambda(K) within the block-projection budget
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S36780, S36660, S37302]
assumes: []
concludes: []
related: [S37020, S37022, S37023, S37025, S36781, S36822, S36863, S1125, S37261]
proofs: [attacks/round56-milestone/02-ull-adversary.md]
referees: [attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md]
superseded_by:
tags: [W-state, product, Lagrangian-distance, ball-growth, structure, second-layer, polynomial]
lean:
statement_sha: 65953ff750ad41d7
---

## Statement

There are constants $C\ge2$ and $A\ge1$ with the following property. Let $B$ be a coordinate set, $\phi:\mathbb F_2^n\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with all $c_u\ne0$ and no nonempty $N\subseteq T$ with $\sum_{u\in N}c_uu=0$. Let $\delta$ be the Lagrangian distance of S36780, $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$, $\pi_u=\dim\pi_B(A_u)$, and $\Lambda$ as in S36660. If $u\in T$ and the real $r\ge A\Lambda(K)$ satisfy $\pi_u\ge Cr\,|B(u,Cr)|$, then some $v\in T$ has $r\le\delta(u,v)\le Cr$.

## Description

A single-scale, single-centre law. Proved part (S37020(a)): it holds with $C=7$ whenever $r\ge\Delta_u+2H_K+1$, where $\Delta_u=\max_Td-d_u$ is the dimension deficit of the centre; in particular at every top term. So the conjecture is open only in the window $A\Lambda(K)\le r<\Delta_u+2H_K+1$, at scales below the deficit of the centre. The proof of S37020(a) fails there for one reason: far terms bigger than a member $u'$ of the ball can be aligned on $A_{u'}$ (aligned ancestors: $A_{u'}$ essentially inside $A_w$, $w/u'$ of low deficiency), so the ball is not closed. Aligned ancestors occur in benign decompositions (the staircase: $t$ is an aligned ancestor of each cut piece $u_j$ at distance $j$), where the conjecture holds by density, not by closure; so a proof at steep centres needs a density mechanism. Suggested route (no claim): scale skipping costs UC, i.e. run S37022 on flats between $A_u$ and its ancestor's support. Implies S1125 (S37025). Restatement check: about all zero-sum free decompositions of all such $\phi$, no size hypothesis, so no lower bound implies it; non-vacuous at every term with block projection $\ge CA\Lambda(K)$; implies polynomial ball growth (line 12) by S37023, not conversely as far as known; does not posit a configuration inside optimal decompositions of a target. Tests passed: staircases, giant webs S36060, Lagrangian sparsity S36332, layer 1 (vacuous), isolated cut pieces (pushed below the threshold by the dual form of UC; cut pieces only).

## Evidence

`attacks/round55-beyond-linear/17-polynomial-closure.md`, Section 1.6 (statement, proved part, tests) and Section 2 (failing lemma, restatement check).

## History

- 2026-11-22 created in round 55 by line 17.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); proved in round 56 by S37302 (frame change S37300), C=7, A=4; S37261 gives C=2; kind changed from conjecture to theorem.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
