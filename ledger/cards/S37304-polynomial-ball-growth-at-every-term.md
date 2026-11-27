---
id: S37304
aliases: [S37304]
kind: theorem
title: polynomial ball growth at every term - |B(u,r_J)| at least min(2^J, pi_u/(42 r_J)) with r_J = 4 Lambda(K) 22^J, so no geometric chain surrounds any term, and a term with pi_u at least 336 Lambda(K) has (pi_u/(14784 Lambda(K)))^beta nearby terms fixed by one block Pauli
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37302, S37023, S36780, S36660]
assumes: []
concludes: []
related: [S37024, S37025, S37140, S37303, S1125]
proofs: [attacks/round56-milestone/02-ull-adversary.md]
referees: [attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md]
superseded_by:
tags: [W-state, product, Lagrangian-distance, ball-growth, geometric-chain, cluster, NORM-BASED, second-layer]
lean:
statement_sha: ece2580b70e5b084
---

## Statement

Let $B$ be a coordinate set, $\phi:\mathbb F_2^N\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with all $c_v\ne0$ and no nonempty $N_0\subseteq T$ with $\sum_{v\in N_0}c_vv=0$. With $\delta$, $B(u,\rho)$, $\pi_u=\dim\pi_B(A_u)$ and $\Lambda$ as in S37302, put $r_J=4\Lambda(K)\,22^J$ and $\beta=1/\log_244$. (a) For every $u\in T$ and integer $J\ge0$ with $r_J\le\pi_u/2$: $|B(u,r_J)|\ge\min\big(2^J,\pi_u/(42r_J)\big)$. (b) If $u\in T$ has $\pi_u\ge336\Lambda(K)$, there are a real $\rho\ge4\Lambda(K)$, an integer $s\ge0$ with $s+1>(\pi_u/(14784\Lambda(K)))^\beta$, and $s$ elements $w_1,\dots,w_s\in B(u,\rho)\setminus\{u\}$ with $s(\rho+1)\le\pi_u/42$, and a Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $u,w_1,\dots,w_s$.

## Description

Theorem M (S37023) with the law supplied at every centre by S37302 ($C=7$, $r_0=4\Lambda(K)$, $\lambda=22$; $\pi_v$ is 1-Lipschitz by S36780(b)); the Pauli is S36780(d), since $s(\rho+1)\le\pi_u/42\le\pi_u-2$. Consequence for the adversary programme (round 55 line 12, round 56 line 02): for $4\Lambda(K)\le\rho\le\pi_u/2$, $|B(u,\rho)|\ge\min\big(\frac12(\rho/4\Lambda(K))^{1/\log_222},\ \pi_u/(42\rho)\big)$, so a geometric chain (Lagrangian shells with a fixed ratio, $O(\log\rho)$ terms within $\rho$) cannot surround any term, top or not, at scales between $O(\Lambda(K))$ and $\pi_u^{1-c}$; the conclusion of S37025(a) holds at every term, not only at top terms. The coordinator's remark that the law above the deficit alone allows such chains is correct as a metric statement (an ultrametric chain with deficits equal to distances), and is made moot by the deficit-free closure S37301. NORM-BASED through S37020.

## Evidence

`attacks/round56-milestone/02-ull-adversary.md`, Sections 1.4 (Corollary G) and 1.5.

## History

- 2026-11-23 created in round 56 by line 02.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
