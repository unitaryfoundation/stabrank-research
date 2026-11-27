---
id: S37020
aliases: [S37020]
kind: theorem
title: additive near-cluster closure - Lemma Q at every member of the ball makes the shell ratio 6 instead of 8s+2; a top term with p at least (2 Lambda(K)+2 log s+3) s 6^s has s terms within Lagrangian distance D_s and a block Pauli fixing s+1 terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S36780, S36820, S35820, S36660]
assumes: []
concludes: []
related: [S36781, S36782, S36821, S36823, S1125, S37021, S37022, S37023, S37024]
proofs: [attacks/round55-beyond-linear/17-polynomial-closure.md]
referees: [attacks/round55-beyond-linear/20-referee-17.md, attacks/round55-beyond-linear/23-referee-17b.md]
superseded_by:
tags: [W-state, product, cleaning, Lagrangian-distance, near-cluster, uncertainty-principle, NORM-BASED, second-layer]
lean:
statement_sha: 01aaade546e02132
---

## Statement

Let $B$ be a coordinate set, $\phi:\mathbb F_2^n\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with all $c_u\ne0$ and no nonempty $N\subseteq T$ with $\sum_{u\in N}c_uu=0$. Notation of S36780: $\delta$, $d_u=\dim A_u$; $\pi_u=\dim\pi_B(A_u)$, $d_{\max}=\max_Td_u$, $\Delta_u=d_{\max}-d_u$, $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$, $\Lambda$ as in S36660, $H_n=\lfloor\Lambda(K)+\log_2n\rfloor+1$.
(a) Let $u\in T$, $\rho\ge0$ an integer, $n=|B(u,\rho)|$. If $\pi_u\ge\rho+(n-1)(2\rho+1)+2$, then some $v\in T$ has $\rho<\delta(u,v)\le6\rho+\Delta_u+2H_n+1$.
(b) Let $t\in T$ with $d_t=d_{\max}$, $p=\pi_t$, $s\ge1$, $D_s=(2H_s+1)(6^s-1)/5$. If $p\ge s(D_s+1)+2$, in particular if $p\ge(2\Lambda(K)+2\log_2s+3)\,s\,6^s$, then at least $s$ elements $u\ne t$ of $T$ have $\delta(t,u)\le D_s$, and some Hermitian Pauli whose $X$-part has at least two ones in $B$ fixes $t$ and $s$ other elements of $T$.

## Description

Replaces the near-cluster closure S36781 (shell recursion $D_{i+1}=(8s+2)D_i+4s+2G$) by $D_{i+1}=6D_i+2H_s+1$. Proof of (a): if the annulus is empty, the ball $N=B(u,\rho)$ is closed; at each member $u'$ the near sum $S/u'$ is a sum of at most $n$ pieces, each invariant under its own space $I_w(u')$ of codimension $\le2\rho+1$, and far terms $w$ have $\sigma_w(u')\ge2\rho+1+H_n$ (Lemma 1(c) of S36780, with $d_w-d_{u'}\le\Delta_u+\rho$). Lemma Q (S36820) on each face $A_{u'}\cap\{x_a=x_b=1\}$ kills $S/u'$ on the weight-$\ge2$ set without restricting to a coset of the joint invariance space; the joint space is used once, to extend the vanishing to $A_{u'}$, which costs block projection only. So $S=0$, a zero-sum. (b): pigeonhole over $s$ shells and (a) at the top term, then the cluster Pauli of S36780(d). The ratio 6 comes only from re-centring at members (triangle inequality, deficit, near codimension doubled), not from $s$. Gives the $n\log n$ bound S37021. Any fixed ratio still allows geometric chains (line 12); S37023-S37025 reduce the milestone S1125 to the law of (a) without the deficit $\Delta_u$ (ULL, S37024).

## Evidence

`attacks/round55-beyond-linear/17-polynomial-closure.md`, Section 1.1 (Theorem A) and 1.4 (where the ratio comes from).

## History

- 2026-11-22 created in round 55 by line 17.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/20-referee-17.md, attacks/round55-beyond-linear/23-referee-17b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
