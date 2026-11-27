---
id: S36332
aliases: [S36332]
kind: theorem
title: Lagrangian sparsity - in optimal decompositions of W_m, and in decompositions of W_a (x) W_b within X of a+b, Lagrangian balls around high-dimensional terms hold about r + X terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S36330, S36171]
assumes: []
concludes: []
related: [S33801, S35860, S36333, S2303]
proofs: [attacks/round54-second-layer/17-rate-above-one.md]
referees: [attacks/round54-second-layer/19-referee-17.md]
superseded_by:
tags: [W-state, product, Lagrangian, structure, adversary, second-layer, layer-1, NORM-BASED]
lean:
statement_sha: 9ad00f5b8b74fd26
---

## Statement

Let $\delta$ and $\kappa_r$ be as in [[S36330]], and $E_1(m)=12+48\sqrt{32m\log_2(64m)}$.
(a) If $T$ is a decomposition of $W_m$ with $|T|=\lceil m/2\rceil$, then for every $t\in T$ with support dimension $d_t$ and every $1\le r\le d_t-1$: $\kappa_r(t)\le\lceil m/2\rceil-\lceil(m-r-1)/2\rceil\le\frac{r+2}2$; hence $\#\{u\in T:\delta(t,u)\le r-s\}\le\frac{r+2}{2(1-2^{-s})}$ for every $s\ge1$.
(b) If $T$ spans $W_a\otimes W_b$, $1\le a,b\le m$, $|T|=a+b+X$, $t\in T$, $1\le r\le\dim\pi_{B_1}(A_t)-1$ and $\min(a-r-1,b)>E_1(m)$, then $\kappa_r(t)\le r+1+X+2E_1(m)+4$, hence $\#\{u\in T:\delta(t,u)\le r-s\}\le(r+1+X+2E_1(m)+4)/(1-2^{-s})$ for every $s\ge1$.

## Description

Upper half of the cluster move [[S36330]]: combine it with $\chi(W_k)=\lceil k/2\rceil$ ([[S0030]]) or with slope one ([[S36171]], NORM-BASED through [[S2303]]). Reading: a decomposition of $W_a\otimes W_b$ at slope one is Lagrangian-sparse around every term of large block projection, up to an additive $X+O(\sqrt{m\log m})$; at layer 1 an optimal decomposition has at most $\frac D2+O(\log D)$ terms within Lagrangian distance $D$ of any term of dimension $\ge D+\log_2D+O(1)$ (take $s=\lceil\log_2(D+2)\rceil$). A necessary condition for adversaries (line 18). Consistency: the layer-1 giant web S35860 violates (a) (its staircase is a unit-step Lagrangian path), as it must since it is not optimal; pair decompositions have dimension $\le2$ and are not constrained. Whether the additive slack in (b) can be $o(r)$ at all scales is the open statement [[S36333]].

## Evidence

`attacks/round54-second-layer/17-rate-above-one.md`, Section 1.4 (Theorem D) and 1.5 (test T1).

## History

- 2026-11-22 created in round 54 by line 17.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/19-referee-17.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
