---
id: S37262
aliases: [S37262]
kind: theorem
title: square-root cluster at a top term - if pi_t is at least 2 (s+1)^2 H_K, then s other terms have sum of (delta+1) at most pi_t - 2 and one Hermitian Pauli with two ones of its X-part in B fixes t and them
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37260, S36780, S36660]
assumes: []
concludes: []
related: [S37020, S37261, S37263, S37023, S37025, S1125]
proofs: [attacks/round56-milestone/01-ull-window.md]
referees: [attacks/round56-milestone/08-referee-01a.md, attacks/round56-milestone/09-referee-01b.md]
superseded_by:
tags: [W-state, product, cluster, Pauli-stabilizer, Lagrangian-distance, NORM-BASED, second-layer]
lean:
statement_sha: 6e10705047530167
---

## Statement

Let $B$ be a coordinate set, $\phi:\mathbb F_2^n\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with all $c_v\ne0$ and no nonempty $N\subseteq T$ with $\sum_{v\in N}c_vv=0$. Let $\delta$ be the Lagrangian distance of S36780, $H_K=\lfloor\Lambda(K)+\log_2K\rfloor+1$ with $\Lambda$ of S36660, and let $t\in T$ have $\dim V_t=\max_{v\in T}\dim V_v$ and $p=\dim\pi_B(V_t)$. If $s\ge0$ is an integer with $p\ge2(s+1)^2H_K$, then there are distinct $u_1,\dots,u_s\in T\setminus\{t\}$ with $\sum_{i=1}^s(\delta(t,u_i)+1)\le p-2$, and some Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $t,u_1,\dots,u_s$.

## Description

Replaces the shell recursion of S37020(b) ($s$ terms within $\approx6^s\Lambda(K)$) by linear density: $s$ terms within $2sH_K$. Proof: with the levels $\ell$ of S37260 relative to $t$, S37260(c) gives a chain $v_1,v_2,\dots$ with $\ell_{v_j}\le jH_K$ as long as the budget $S(\tau)=\sum_{\ell_v\le\tau}(\ell_v+1)\le p-2$ holds, and S37260(b) gives $\delta(t,v)\le2\ell_v$ (top term). If $s$ steps succeed, the cost is $\le s(s+1)H_K+s\le p-2$. If the budget breaks at a level $\tau_j\le(s-1)H_K$, the terms with $\ell\le\tau_j$ have total cost $\ge p-2$ and each costs $\le2\tau_j+1$, so a greedy subset of cost $\le p-2$ has more than $s$ elements, because $2(s^2-1)H_K+s+3\le2(s+1)^2H_K$. Then S36780(d). With S37261(a) and S37300 the same holds at every term $u$ under $\pi_u\ge(s+1)^2H_K$. NORM-BASED through S37260 (Lemma Q). Used in S37263: at the top term of the descent $s\approx\sqrt{p/H_K}$.

## Evidence

`attacks/round56-milestone/01-ull-window.md`, Section 1.4 (Theorem G).

## History

- 2026-11-23 created in round 56 by line 01.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/08-referee-01a.md, attacks/round56-milestone/09-referee-01b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
